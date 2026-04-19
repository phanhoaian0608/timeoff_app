import requests
import json
import csv
import os
from datetime import datetime

# Read cookie from file and parse to dict
print("Get cookie...")

with open('cookie.txt', 'r') as f:
    cookies = dict(item.split('=', 1) for item in f.read().strip().split(';'))

# Configurable type IDs
TYPE_IDS = [77, 78, 79, 80, 81, 82, 83, 84, 85, 87, 90, 91, 92, 96, 98, 99]
BASE_URL = 'https://sai.bamboohr.com/time_off/table/requests?id=676&type={type_id}&year=2026'
DETAIL_URL = 'https://sai.bamboohr.com/time_off/requests/edit?id={id}&employeeId={employeeId}&isDateFormattingIso=true'

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'en-US,en;q=0.5',
    'Connection': 'keep-alive',
}

EXPORT_DIR = 'export'
# Generate filename with current datetime
now_str = datetime.now().strftime('%m%d%y_%H%M%S')
EXPORT_PATH = os.path.join(EXPORT_DIR, f'exported_{now_str}.csv')

# Ensure export directory exists
os.makedirs(EXPORT_DIR, exist_ok=True)

# Prepare CSV headers
base_headers = [
    ('id', 'ID'),
    ('requestedYmd', 'Request Date'),
    ('startYmd', 'Start Date'),
    ('endYmd', 'End Date'),
    ('hours', 'Amount'),
    ('translatedStatus', 'Status'),
    ('typeName', 'Request Type'),
]

def fetch_requests(type_id):
    url = BASE_URL.format(type_id=type_id)
    try:
        resp = requests.get(url, headers=HEADERS, cookies=cookies)
        data = resp.json()
    except Exception:
        return []
    type_name = data.get('type', {}).get('name', f'Type {type_id}')
    reqs = data.get('requests', {})
    if isinstance(reqs, dict):
        req_iter = reqs.values()
    elif isinstance(reqs, list):
        req_iter = reqs
    else:
        req_iter = []
    result = []
    for req in req_iter:
        result.append({
            'id': req.get('id'),
            'requestedYmd': req.get('requestedYmd'),
            'startYmd': req.get('startYmd'),
            'endYmd': req.get('endYmd'),
            'hours': req.get('hours'),
            'translatedStatus': req.get('translatedStatus'),
            'typeName': type_name,
            'timeOffTypeId': req.get('timeOffTypeId'),
            'employeeId': req.get('employeeId')
        })
    return result

def fetch_details(item):
    url = DETAIL_URL.format(id=item['id'], employeeId=item['employeeId'])
    try:
        resp = requests.get(url, headers=HEADERS, cookies=cookies)
        data = resp.json()
        item['details'] = data.get('dailyAmounts', [])
    except Exception:
        item['details'] = []
    return item

# Aggregate all requests
print("Fetch leave request data...")

all_results = []
for type_id in TYPE_IDS:
    all_results.extend(fetch_requests(type_id))

# Sort by startYmd
all_results.sort(key=lambda x: x['startYmd'] or "")

# Fetch details for each request
print("Fetch detail...")

for item in all_results:
    fetch_details(item)

# Collect all unique detail dates for dynamic columns
all_detail_dates = set()
for item in all_results:
    for detail in item.get('details', []):
        all_detail_dates.add(detail.get('date'))
all_detail_dates = sorted(all_detail_dates)

# Prepare CSV header row
header_row = [h[1] for h in base_headers] + ['Detail']

# Write to CSV
print("Generating csv file...")

with open(EXPORT_PATH, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(header_row)
    for item in all_results:
        row = [item.get(h[0], '') for h in base_headers]
        # Format details as bullet points
        details = item.get('details', [])
        if details:
            detail_str = '\n'.join(f" - {d.get('date', '')} : {d.get('amount', '')}" for d in details)
        else:
            detail_str = ''
        row.append(detail_str)
        writer.writerow(row)

print(f"Exported file successfully to {EXPORT_PATH}")

# print(json.dumps(all_results, indent=2))

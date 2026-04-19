import requests
from datetime import datetime
import xml.etree.ElementTree as ET
import json
import csv
import os

# Read cookie from file and parse to dict
def get_cookies():
    with open('cookie.txt', 'r') as f:
        return dict(item.split('=', 1) for item in f.read().strip().split(';'))

def validate_date(date_str):
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def main():
    import sys

    # Check if dates are provided as command line arguments
    if len(sys.argv) >= 3:
        start_date = sys.argv[1]
        end_date = sys.argv[2]

        if not validate_date(start_date):
            print(f'Invalid start date format: {start_date}. Please use yyyy-MM-dd.')
            sys.exit(1)
        if not validate_date(end_date):
            print(f'Invalid end date format: {end_date}. Please use yyyy-MM-dd.')
            sys.exit(1)
    else:
        # Interactive mode
        start_date = input('Enter start date (yyyy-MM-dd): ')
        while not validate_date(start_date):
            print('Invalid format. Please use yyyy-MM-dd.')
            start_date = input('Enter start date (yyyy-MM-dd): ')

        end_date = input('Enter end date (yyyy-MM-dd): ')
        while not validate_date(end_date):
            print('Invalid format. Please use yyyy-MM-dd.')
            end_date = input('Enter end date (yyyy-MM-dd): ')

    url = f'https://sai.bamboohr.com/api/v1/time_off/requests?action=view&start={start_date}&end={end_date}'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Accept-Language': 'en-US,en;q=0.5',
        'Connection': 'keep-alive',
    }
    cookies = get_cookies()

    print(f'Calling API: {url}')
    response = requests.get(url, headers=headers, cookies=cookies)
    if response.status_code == 200:
        try:
            root = ET.fromstring(response.text)
            def etree_to_dict(t):
                d = {t.tag: {}}
                children = list(t)
                if children:
                    dd = {}
                    for dc in map(etree_to_dict, children):
                        for k, v in dc.items():
                            if k in dd:
                                if not isinstance(dd[k], list):
                                    dd[k] = [dd[k]]
                                dd[k].append(v)
                            else:
                                dd[k] = v
                    d = {t.tag: dd}
                if t.attrib:
                    d[t.tag].update(('@' + k, v) for k, v in t.attrib.items())
                text = (t.text or '').strip()
                if text:
                    if children or t.attrib:
                        d[t.tag]['#text'] = text
                    else:
                        d[t.tag] = text
                return d
            data = etree_to_dict(root)
            requests_list = data['requests'].get('request', [])
            if isinstance(requests_list, dict):
                requests_list = [requests_list]
            def get_employee_name(req):
                emp = req.get('employee')
                if isinstance(emp, dict):
                    return emp.get('#text', '')
                return emp or ''
            sorted_requests = sorted(requests_list, key=get_employee_name)
            # Prepare CSV export
            export_dir = 'export'
            os.makedirs(export_dir, exist_ok=True)
            csv_path = os.path.join(export_dir, f'timeoff_{start_date}_to_{end_date}.csv')
            # Collect all unique date keys for detail columns
            all_dates = set()
            details_per_row = []
            for req in sorted_requests:
                dates = req.get('dates', {}).get('date', [])
                if isinstance(dates, dict):
                    dates = [dates]
                detail = {}
                for d in dates:
                    ymd = d.get('@ymd')
                    amount = d.get('@amount')
                    if ymd:
                        detail[ymd] = amount
                        all_dates.add(ymd)
                details_per_row.append(detail)
            all_dates = sorted(all_dates)
            # Write CSV
            with open(csv_path, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'name', 'category', 'from', 'to', 'requested', 'status', 'timeoff', 'units', 'timeoff(days)', 'date', 'amount', 'amount(days)'
                ]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                for req, detail in zip(sorted_requests, details_per_row):
                    base_row = {
                        'name': req.get('employee', {}).get('#text', ''),
                        'category': req.get('type', {}).get('#text', ''),
                        'from': req.get('start', ''),
                        'to': req.get('end', ''),
                        'requested': req.get('created', ''),
                        'status': req.get('status', {}).get('#text', ''),
                        'timeoff': req.get('amount', {}).get('#text', ''),
                        'units': req.get('amount', {}).get('@unit', ''),
                    }
                    # Calculate timeoff(days)
                    timeoff_val = base_row['timeoff']
                    units_val = base_row['units']
                    try:
                        if units_val == 'days':
                            timeoff_days = float(timeoff_val) if timeoff_val else 0.0
                        elif units_val == 'hours':
                            timeoff_days = float(timeoff_val) / 8 if timeoff_val else 0.0
                        else:
                            timeoff_days = float(timeoff_val) if timeoff_val else 0.0
                    except Exception:
                        timeoff_days = 0.0
                    base_row['timeoff(days)'] = f"{timeoff_days:.3f}" if timeoff_val else ''
                    if detail:
                        for date, amount in sorted(detail.items()):
                            row = base_row.copy()
                            row['date'] = date
                            row['amount'] = amount
                            # Calculate amount(days)
                            try:
                                if units_val == 'days':
                                    amount_days = float(amount) if amount else 0.0
                                elif units_val == 'hours':
                                    amount_days = float(amount) / 8 if amount else 0.0
                                else:
                                    amount_days = float(amount) if amount else 0.0
                            except Exception:
                                amount_days = 0.0
                            row['amount(days)'] = f"{amount_days:.3f}" if amount else ''
                            writer.writerow(row)
                    else:
                        row = base_row.copy()
                        row['date'] = ''
                        row['amount'] = ''
                        row['amount(days)'] = ''
                        writer.writerow(row)
            print(f'CSV exported to {csv_path}')
            # Print JSON response if needed
            print('API Response (sorted by employee name):')
            print(json.dumps(data, indent=2, ensure_ascii=False))
        except Exception as e:
            print('Could not parse or sort response.')
            print(response.text)
    else:
        print(f'Error: {response.status_code}')
        print('Could not parse response as JSON.')
        print(response.text)

if __name__ == '__main__':
    main()

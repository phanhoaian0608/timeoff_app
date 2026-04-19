import requests
import json
import csv
import os
from datetime import datetime

# Read cookie from file and parse to dict
print("Get cookie...")

with open('cookie.txt', 'r') as f:
    cookies = dict(item.split('=', 1) for item in f.read().strip().split(';'))

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'en-US,en;q=0.5',
    'Connection': 'keep-alive',
}

EXPORT_DIR = 'export'
# Generate filename with current datetime
now_str = datetime.now().strftime('%m%d%y_%H%M%S')
EXPORT_PATH = os.path.join(EXPORT_DIR, f'exported_all_{now_str}.csv')

# Ensure export directory exists
os.makedirs(EXPORT_DIR, exist_ok=True)

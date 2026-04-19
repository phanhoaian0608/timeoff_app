from django.shortcuts import render, redirect
from django.http import FileResponse
from django.contrib import messages
import subprocess
import os
import glob
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent

def index(request):
    """Display the cookie input form"""
    return render(request, 'timeoff/index.html')

def generate_report(request):
    """Handle form submission and run get_timeoff_2.py"""
    if request.method == 'POST':
        cookie_value = request.POST.get('cookie', '').strip()
        start_date = request.POST.get('start_date', '').strip()
        end_date = request.POST.get('end_date', '').strip()

        if not cookie_value:
            messages.error(request, 'Please enter a cookie value')
            return redirect('index')

        if not start_date or not end_date:
            messages.error(request, 'Please enter both start and end dates')
            return redirect('index')

        # Validate date format
        try:
            datetime.strptime(start_date, '%Y-%m-%d')
            datetime.strptime(end_date, '%Y-%m-%d')
        except ValueError:
            messages.error(request, 'Invalid date format. Please use yyyy-MM-dd (e.g., 2026-01-01)')
            return redirect('index')

        # Save cookie to cookie.txt
        cookie_path = os.path.join(BASE_DIR, 'cookie.txt')
        try:
            with open(cookie_path, 'w') as f:
                f.write(cookie_value)
        except Exception as e:
            messages.error(request, f'Error saving cookie: {str(e)}')
            return redirect('index')

        # Run get_timeoff_2.py with date arguments
        script_path = os.path.join(BASE_DIR, 'get_timeoff_2.py')
        try:
            result = subprocess.run(
                ['python', script_path, start_date, end_date],
                capture_output=True,
                text=True,
                cwd=BASE_DIR
            )

            if result.returncode != 0:
                messages.error(request, f'Error running script: {result.stderr}')
                return redirect('index')

            # Find the CSV file with the specific date range
            export_dir = os.path.join(BASE_DIR, 'export')
            csv_filename = f'timeoff_{start_date}_to_{end_date}.csv'
            csv_path = os.path.join(export_dir, csv_filename)

            if not os.path.exists(csv_path):
                messages.error(request, f'CSV file was not generated: {csv_filename}')
                return redirect('index')

            # Return the file as download
            # Open file without 'with' statement - FileResponse will handle closing it
            response = FileResponse(open(csv_path, 'rb'), content_type='text/csv')
            response['Content-Disposition'] = f'attachment; filename="{csv_filename}"'
            return response

        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            return redirect('index')

    return redirect('index')


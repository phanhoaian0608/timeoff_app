# Time Off Report Generator - Django Web App

A simple Django web application that allows you to input a cookie and generate time off reports from BambooHR.

## Features

- Simple web interface to input cookie values
- Automatically runs getdata.py script with the provided cookie
- Generates and downloads CSV reports
- Beautiful, modern UI with gradient design

## Installation

1. Make sure Python is installed on your system
2. Install Django (if not already installed):
   ```
   pip install django
   ```

3. Install required dependencies:
   ```
   pip install requests
   ```

## Running the Application

### Option 1: Using the Batch File (Easiest)
Double-click `run_webapp.bat` to start the server

### Option 2: Using Command Line
1. Open a terminal/command prompt
2. Navigate to the project directory:
   ```
   cd C:\Users\an.phanhoai\PycharmProjects\PythonProject
   ```
3. Run the Django server:
   ```
   python manage.py runserver
   ```

## Usage

1. Start the web server (see above)
2. Open your browser and go to: `http://127.0.0.1:8000`
3. Paste your BambooHR cookie into the text area
4. Click "Generate Report"
5. The CSV file will be automatically downloaded

## How to Get Your Cookie

1. Open BambooHR in your browser
2. Press F12 to open Developer Tools
3. Go to the "Application" or "Storage" tab
4. Click on "Cookies" in the sidebar
5. Copy all cookies as a single string (e.g., `session=abc123; token=xyz789; ...`)

## Project Structure

```
PythonProject/
├── webapp/              # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── timeoff/            # Django app
│   ├── templates/
│   │   └── timeoff/
│   │       └── index.html
│   ├── views.py
│   └── urls.py
├── getdata.py          # Script that generates the CSV report
├── cookie.txt          # Stores the cookie (auto-generated)
├── export/             # Directory where CSV files are saved
├── manage.py           # Django management script
└── run_webapp.bat      # Batch file to start the server

```

## Notes

- The cookie is saved to `cookie.txt` and will be overwritten each time you submit the form
- CSV files are saved in the `export/` directory with timestamps
- The most recent CSV file is automatically downloaded after generation

## Troubleshooting

If you encounter any errors:
1. Make sure all dependencies are installed (`django`, `requests`)
2. Check that `getdata.py` exists in the project directory
3. Ensure the `export/` directory exists (it should be created automatically)
4. Verify your cookie is valid and hasn't expired

## Stopping the Server

Press `Ctrl+C` in the terminal to stop the Django development server.


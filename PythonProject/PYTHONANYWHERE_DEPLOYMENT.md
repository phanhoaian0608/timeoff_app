# 🚀 PythonAnywhere Deployment Guide

## Step-by-Step Guide to Deploy Your Time Off Report Generator

---

## ✅ Prerequisites Checklist

Before you start, make sure you have:
- [x] requirements.txt file created ✓
- [x] settings.py updated with ALLOWED_HOSTS ✓
- [x] settings.py updated with STATIC_ROOT ✓
- [ ] PythonAnywhere account (we'll create this)

---

## 📋 Step 1: Create PythonAnywhere Account

1. Go to: **https://www.pythonanywhere.com**
2. Click **"Start running Python online in less than a minute!"**
3. Click **"Create a Beginner account"**
4. Fill in your details:
   - Username (remember this - it will be in your URL)
   - Email
   - Password
5. **No credit card required!**

---

## 📁 Step 2: Upload Your Project Files

### Method A: Using the Files Tab (Recommended for beginners)

1. **Login to PythonAnywhere**
2. Go to **"Files"** tab
3. Navigate to: `/home/yourusername/`
4. Click **"New directory"** and create: `timeoff_app`
5. Click on `timeoff_app` to enter the directory

6. **Upload these folders and files:**
   
   Click **"Upload a file"** for each file:
   
   **Root level files:**
   - manage.py
   - requirements.txt
   - get_timeoff_2.py
   - getcookie.py (optional)
   
   **Create and upload the `webapp` folder:**
   - Create directory: `webapp`
   - Upload to webapp/:
     - `__init__.py` (if exists)
     - settings.py
     - urls.py
     - wsgi.py
   
   **Create and upload the `timeoff` folder:**
   - Create directory: `timeoff`
   - Upload to timeoff/:
     - `__init__.py` (if exists)
     - views.py
     - urls.py
     - models.py
     - admin.py
     - apps.py
   
   **Create templates:**
   - Create directory: `timeoff/templates`
   - Create directory: `timeoff/templates/timeoff`
   - Upload `index.html` to `timeoff/templates/timeoff/`
   
   **Create export directory:**
   - Create directory: `export`

### Method B: Using Git (If you're comfortable with Git)

1. Open **"Consoles"** tab → **"Bash"** console
2. Clone your repository:
   ```bash
   cd ~
   git clone https://github.com/yourusername/your-repo.git timeoff_app
   cd timeoff_app
   ```

---

## 🔧 Step 3: Install Python Packages

1. Go to **"Consoles"** tab
2. Click **"Bash"** to open a Bash console
3. Run these commands:

```bash
cd ~/timeoff_app
pip3.10 install --user -r requirements.txt
```

Wait for installation to complete. You should see:
```
Successfully installed django-6.0.4 requests-2.31.0 ...
```

---

## 🌐 Step 4: Create Web App

1. Go to **"Web"** tab
2. Click **"Add a new web app"**
3. Click **"Next"** (ignore the domain message)
4. Select **"Manual configuration"** (NOT Django!)
5. Select **Python 3.10**
6. Click **"Next"**

Your web app is created! But it's not configured yet...

---

## ⚙️ Step 5: Configure Web App

### A. Set Source Code Path

1. In the **"Web"** tab, scroll to **"Code"** section
2. Click **"Source code:"** link (or edit the path)
3. Enter: `/home/yourusername/timeoff_app`
   - **Replace `yourusername` with your actual PythonAnywhere username!**
4. Click the checkmark to save

### B. Set Working Directory

1. In the **"Code"** section
2. Click **"Working directory:"** link
3. Enter: `/home/yourusername/timeoff_app`
4. Click the checkmark to save

### C. Configure WSGI File

1. Scroll to **"Code"** section
2. Click on the **WSGI configuration file** link
   - It will be something like: `/var/www/yourusername_pythonanywhere_com_wsgi.py`
3. **DELETE ALL CONTENT** in the file
4. **Replace with this code:**

```python
import os
import sys

# Add your project directory to the sys.path
path = '/home/yourusername/timeoff_app'  # ⚠️ REPLACE yourusername!
if path not in sys.path:
    sys.path.insert(0, path)

# Set Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'webapp.settings'

# Import Django WSGI application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

5. **IMPORTANT:** Replace `yourusername` with your actual username (2 places!)
6. Click **"Save"** (top right)

---

## 🗄️ Step 6: Set Up Database

1. Go back to **"Consoles"** tab
2. Open a **Bash console**
3. Run these commands:

```bash
cd ~/timeoff_app
python3.10 manage.py migrate
```

You should see:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  ...
```

---

## 📂 Step 7: Collect Static Files

Still in the Bash console, run:

```bash
python3.10 manage.py collectstatic
```

Type **yes** when prompted. This collects all static files.

---

## 🎨 Step 8: Configure Static Files (Important!)

1. Go back to **"Web"** tab
2. Scroll to **"Static files"** section
3. Click **"Enter URL"** and add:

   **URL:** `/static/`
   **Directory:** `/home/yourusername/timeoff_app/staticfiles`
   
   ⚠️ **Replace `yourusername`!**

4. Click the checkmark to save

---

## 🚀 Step 9: Reload Your Web App

1. Scroll to the top of the **"Web"** tab
2. Click the big green **"Reload yourusername.pythonanywhere.com"** button
3. Wait for the reload to complete

---

## 🎉 Step 10: Test Your App!

1. Click the link at the top: **yourusername.pythonanywhere.com**
2. Your Time Off Report Generator should load!
3. You should see:
   - Start Date field
   - End Date field
   - Cookie input field
   - Beautiful purple gradient background

---

## 🧪 Test the App

1. Select a start date (e.g., 2026-01-01)
2. Select an end date (e.g., 2026-12-31)
3. Paste your BambooHR cookie
4. Click **"Generate Report"**
5. CSV file should download!

---

## ❗ Troubleshooting

### If you see "Something went wrong" or 500 error:

1. **Check Error Log:**
   - Go to **"Web"** tab
   - Scroll to **"Log files"**
   - Click **"Error log"**
   - Look for the latest error message

2. **Common Issues:**

   **Issue:** ImportError: No module named 'webapp'
   - **Fix:** Check WSGI file has correct path
   - Make sure path is: `/home/yourusername/timeoff_app`

   **Issue:** ModuleNotFoundError: No module named 'django'
   - **Fix:** Reinstall packages:
     ```bash
     cd ~/timeoff_app
     pip3.10 install --user -r requirements.txt
     ```

   **Issue:** CSRF verification failed
   - **Fix:** Clear browser cache and cookies
   - Try in incognito/private browsing mode

   **Issue:** Static files not loading
   - **Fix:** Run collectstatic again:
     ```bash
     cd ~/timeoff_app
     python3.10 manage.py collectstatic
     ```
   - Check static files configuration in Web tab

3. **Still not working?**
   - Go to **"Web"** tab
   - Click **"Reload"** button again
   - Clear browser cache
   - Check all paths have your correct username

---

## 🔒 Security Tips

After your app is working:

1. **Update ALLOWED_HOSTS:**
   - Edit `webapp/settings.py`
   - Change: `ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']`
   - Reload web app

2. **Turn off DEBUG in production:**
   - Edit `webapp/settings.py`
   - Change: `DEBUG = False`
   - Reload web app

---

## 📝 File Checklist

Make sure you uploaded these files to `/home/yourusername/timeoff_app/`:

```
timeoff_app/
├── manage.py ✓
├── requirements.txt ✓
├── get_timeoff_2.py ✓
├── export/ (empty folder) ✓
├── webapp/
│   ├── __init__.py
│   ├── settings.py ✓
│   ├── urls.py ✓
│   └── wsgi.py ✓
└── timeoff/
    ├── __init__.py
    ├── views.py ✓
    ├── urls.py ✓
    ├── models.py ✓
    ├── admin.py
    ├── apps.py
    └── templates/
        └── timeoff/
            └── index.html ✓
```

---

## 🎯 Your Live URL

After deployment, your app will be available at:

**https://yourusername.pythonanywhere.com**

(Replace `yourusername` with your actual PythonAnywhere username)

---

## 💡 Quick Reference

**PythonAnywhere URLs:**
- Dashboard: https://www.pythonanywhere.com/user/yourusername/
- Web app config: https://www.pythonanywhere.com/user/yourusername/webapps/
- Files browser: https://www.pythonanywhere.com/user/yourusername/files/
- Consoles: https://www.pythonanywhere.com/user/yourusername/consoles/

**Useful Commands:**
```bash
# Navigate to project
cd ~/timeoff_app

# Install packages
pip3.10 install --user -r requirements.txt

# Run migrations
python3.10 manage.py migrate

# Collect static files
python3.10 manage.py collectstatic

# Check Django version
python3.10 -m django --version
```

---

## 🆘 Need Help?

1. Check PythonAnywhere Forums: https://www.pythonanywhere.com/forums/
2. Check error logs in Web tab
3. Make sure all paths use YOUR username
4. Verify all files are uploaded

---

**🎉 Congratulations! Your app is now live on the internet!** 🎉

Share your URL: **https://yourusername.pythonanywhere.com**


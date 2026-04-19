# ✅ PythonAnywhere Deployment Checklist

## Quick Start Guide - Follow These Steps

### 📝 Before You Start
- [x] requirements.txt created
- [x] settings.py updated
- [ ] PythonAnywhere account created

---

### 🚀 Deployment Steps

#### 1️⃣ Sign Up
- [ ] Go to https://www.pythonanywhere.com
- [ ] Create free "Beginner" account
- [ ] Remember your username: ________________

#### 2️⃣ Upload Files
- [ ] Go to "Files" tab
- [ ] Create directory: `/home/yourusername/timeoff_app`
- [ ] Upload all project files (see PYTHONANYWHERE_DEPLOYMENT.md)

#### 3️⃣ Install Packages
- [ ] Open "Consoles" → "Bash"
- [ ] Run: `cd ~/timeoff_app`
- [ ] Run: `pip3.10 install --user -r requirements.txt`

#### 4️⃣ Create Web App
- [ ] Go to "Web" tab
- [ ] Click "Add a new web app"
- [ ] Choose "Manual configuration"
- [ ] Select Python 3.10

#### 5️⃣ Configure Paths
- [ ] Set Source code: `/home/yourusername/timeoff_app`
- [ ] Set Working directory: `/home/yourusername/timeoff_app`

#### 6️⃣ Edit WSGI File
- [ ] Click WSGI configuration file link
- [ ] Replace content with code from deployment guide
- [ ] Update "yourusername" to your actual username
- [ ] Save file

#### 7️⃣ Database Setup
- [ ] In Bash console: `cd ~/timeoff_app`
- [ ] Run: `python3.10 manage.py migrate`
- [ ] Run: `python3.10 manage.py collectstatic`

#### 8️⃣ Static Files
- [ ] In "Web" tab, scroll to "Static files"
- [ ] Add URL: `/static/`
- [ ] Add Directory: `/home/yourusername/timeoff_app/staticfiles`

#### 9️⃣ Reload
- [ ] Click green "Reload" button at top

#### 🔟 Test
- [ ] Click your site URL
- [ ] Test the form with sample data

---

## ⚠️ Important Reminders

1. Replace "yourusername" with YOUR actual PythonAnywhere username everywhere!
2. Make sure to create the `export` directory
3. Upload ALL folders: webapp, timeoff (with templates)
4. Check error logs if something doesn't work

---

## 🎯 Your Site URL
https://____________.pythonanywhere.com
(Fill in your username)

---

## 📚 Full Details
See PYTHONANYWHERE_DEPLOYMENT.md for detailed step-by-step instructions!

---

**Time to Deploy:** ~15 minutes
**Difficulty:** Easy ⭐
**Cost:** FREE forever! 🎉


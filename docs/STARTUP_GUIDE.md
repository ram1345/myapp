# 🚀 Quick Startup Guide

## ⚡ Get Running in 5 Minutes

### 1. Prerequisites Check
```bash
# Check Python version (should be 3.10+)
python --version
# or
python3 --version

# If Python not found, install from python.org
```

### 2. Create Virtual Environment
```bash
# Navigate to project directory
cd registrationApp

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Windows (Command Prompt):
venv\Scripts\activate.bat
# Linux/Mac:
source venv/bin/activate

# You should see (venv) at the start of your prompt
```

### 3. Install Dependencies
```bash
# Install required packages
pip install -r requirements.txt

# Verify Django installation
python -c "import django; print(django.get_version())"
```

### 4. Setup Database
```bash
# Run migrations
python manage.py migrate

# Create admin user and sample data
python setup_admin.py
```

### 5. Start the System
```bash
# Start development server
python manage.py runserver
```

### 2. Access the System
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Login**: `admin` / `admin123`

### 3. Quick Setup (First Time Only)
```bash
# Run migrations
python manage.py migrate

# Create admin user and sample data
python setup_admin.py
```

## 🎯 What You Can Do Right Now

### As Administrator
- ✅ Create courses and modules
- ✅ Manage student accounts
- ✅ Approve module registrations
- ✅ Generate reports
- ✅ Export data to CSV

### As Student
- ✅ Register for an account
- ✅ Browse available courses
- ✅ Register for modules
- ✅ Track academic progress
- ✅ Update profile information

## 🔑 Default Access

| Role | Username | Password | Access URL |
|------|----------|----------|------------|
| **Admin** | `admin` | `admin123` | `/admin/` |
| **Student** | Register new account | Your choice | `/register/` |

## 📱 Complete URL Reference

### Essential URLs
- **Home**: `http://127.0.0.1:8000/`
- **Admin Panel**: `http://127.0.0.1:8000/admin/`
- **User Registration**: `http://127.0.0.1:8000/register/`
- **User Login**: `http://127.0.0.1:8000/accounts/login/`

### Academic URLs
- **Courses**: `http://127.0.0.1:8000/courses/`
- **Modules**: `http://127.0.0.1:8000/modules/`
- **Profile**: `http://127.0.0.1:8000/profile/`
- **My Registrations**: `http://127.0.0.1:8000/my-registrations/`

### Admin Features
- **Admin Dashboard**: `http://127.0.0.1:8000/admin/dashboard/`
- **Bulk Operations**: `http://127.0.0.1:8000/admin/bulk-operations/`
- **CSV Import**: `http://127.0.0.1:8000/admin/csv-import/`
- **Audit Logs**: `http://127.0.0.1:8000/admin/audit-logs/`
- **Reports**: `http://127.0.0.1:8000/admin/reports/`

### API Endpoints
- **Modules API**: `http://127.0.0.1:8000/api/modules/`
- **External API**: `http://127.0.0.1:8000/api/external/`

## 🚨 Need Help?

### Common Issues & Solutions

#### Virtual Environment Problems
```bash
# If activation doesn't work:
# Windows PowerShell:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1

# Windows Command Prompt:
venv\Scripts\activate.bat

# Linux/Mac:
source venv/bin/activate
```

#### Python Not Found
```bash
# Windows - Try:
py --version
python3 --version

# Linux/Mac - Try:
python3 --version
which python3
```

#### Pip Installation Errors
```bash
# Upgrade pip first:
python -m pip install --upgrade pip

# Install with user flag:
pip install --user -r requirements.txt
```

### Getting Help
1. **Check Instructions**: See `INSTRUCTIONS.md` for detailed guide
2. **Run Setup**: `python setup_admin.py` for automatic configuration
3. **Check Logs**: Look for error messages in the terminal
4. **Verify Database**: Ensure migrations are applied
5. **Check Python Version**: Must be 3.10 or higher

## 🎉 You're Ready!

The system is now running and ready for use. Start by logging into the admin panel to create courses and modules, then let students register and start using the system!

## 🔗 Quick URL Access

### Essential URLs
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **User Registration**: http://127.0.0.1:8000/register/
- **Modules List**: http://127.0.0.1:8000/modules/

### Admin Features
- **Dashboard**: http://127.0.0.1:8000/admin/dashboard/
- **Bulk Operations**: http://127.0.0.1:8000/admin/bulk-operations/
- **Reports**: http://127.0.0.1:8000/admin/reports/

---

**Next Steps**: 
1. Read `INSTRUCTIONS.md` for comprehensive usage instructions
2. Check `URL_REFERENCE.md` for complete URL listing
3. Use `SETUP_CHECKLIST.md` to verify your setup

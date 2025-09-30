# ✅ Complete Setup Checklist

## 🎯 Pre-Setup Checklist
- [ ] **Python 3.10+** installed and accessible
- [ ] **Git** installed (optional but recommended)
- [ ] **Project files** downloaded/extracted
- [ ] **Command line/terminal** ready

## 🐍 Python Installation

### Windows
- [ ] Download Python from [python.org](https://www.python.org/downloads/)
- [ ] Run installer as Administrator
- [ ] ✅ Check "Add Python to PATH"
- [ ] ✅ Check "Install for all users"
- [ ] Complete installation
- [ ] Verify: `python --version` or `py --version`

### Linux (Ubuntu/Debian)
- [ ] Update package list: `sudo apt update`
- [ ] Install Python: `sudo apt install python3 python3-venv python3-pip`
- [ ] Verify: `python3 --version`

### Linux (CentOS/RHEL)
- [ ] Install Python: `sudo yum install python3 python3-pip`
- [ ] Verify: `python3 --version`

### macOS
- [ ] Install Homebrew: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`
- [ ] Install Python: `brew install python3`
- [ ] Verify: `python3 --version`

## 🏗️ Project Setup

### 1. Navigate to Project
- [ ] Open terminal/command prompt
- [ ] Navigate to project directory: `cd registrationApp`
- [ ] Verify you're in the right location: `ls` or `dir`

### 2. Create Virtual Environment
- [ ] Create virtual environment: `python -m venv venv`
- [ ] Verify venv folder created: `ls` or `dir`

### 3. Activate Virtual Environment
- [ ] **Windows PowerShell**: `.\venv\Scripts\Activate.ps1`
- [ ] **Windows Command Prompt**: `venv\Scripts\activate.bat`
- [ ] **Linux/macOS**: `source venv/bin/activate`
- [ ] ✅ Verify activation: `(venv)` appears in prompt

### 4. Install Dependencies
- [ ] Upgrade pip: `python -m pip install --upgrade pip`
- [ ] Install requirements: `pip install -r requirements.txt`
- [ ] ✅ Verify Django: `python -c "import django; print(django.get_version())"`

## 🗄️ Database Setup

### 1. Run Migrations
- [ ] Create migrations: `python manage.py makemigrations`
- [ ] Apply migrations: `python manage.py migrate`
- [ ] ✅ Verify migrations: `python manage.py showmigrations`

### 2. Create Admin User
- [ ] Run setup script: `python setup_admin.py`
- [ ] ✅ Verify admin user created
- [ ] ✅ Note credentials: `admin` / `admin123`

## 🚀 Start the System

### 1. Start Server
- [ ] Start development server: `python manage.py runserver`
- [ ] ✅ Server starts without errors
- [ ] ✅ Note the URL (usually http://127.0.0.1:8000/)

### 2. Test Access
- [ ] **Main Site**: Navigate to http://127.0.0.1:8000/
- [ ] **Admin Panel**: Navigate to http://127.0.0.1:8000/admin/
- [ ] **Login**: Use `admin` / `admin123`
- [ ] ✅ Admin interface loads correctly

## 🔧 Post-Setup Configuration

### 1. Create Sample Data
- [ ] Login to admin panel
- [ ] Create a test course
- [ ] Create a test module
- [ ] ✅ Verify data appears correctly

### 2. Test Student Registration
- [ ] Go to main site: http://127.0.0.1:8000/
- [ ] Click "Register" or navigate to /register/
- [ ] Create a test student account
- [ ] ✅ Verify student can login

### 3. Test Module Registration
- [ ] Login as student
- [ ] Browse available modules
- [ ] Register for a module
- [ ] ✅ Verify registration appears in admin

## 🚨 Troubleshooting Checklist

### Virtual Environment Issues
- [ ] Python version is 3.10+: `python --version`
- [ ] Virtual environment created: `ls venv/` or `dir venv`
- [ ] Activation script exists: `ls venv/bin/activate` or `dir venv\Scripts\`
- [ ] Virtual environment activated: `(venv)` in prompt

### Installation Issues
- [ ] Pip is up to date: `pip --version`
- [ ] Requirements file exists: `ls requirements.txt`
- [ ] No permission errors during installation
- [ ] Django imports successfully: `python -c "import django"`

### Database Issues
- [ ] Migrations created: `python manage.py makemigrations`
- [ ] Migrations applied: `python manage.py migrate`
- [ ] Database file exists: `ls db.sqlite3`
- [ ] Admin user created: `python setup_admin.py`

### Server Issues
- [ ] No port conflicts (8000 is available)
- [ ] Firewall allows local connections
- [ ] Server starts without errors
- [ ] Can access localhost:8000 in browser

## 🎉 Success Indicators

### System Ready When:
- [ ] ✅ Virtual environment activates without errors
- [ ] ✅ All dependencies install successfully
- [ ] ✅ Database migrations complete
- [ ] ✅ Admin user created and accessible
- [ ] ✅ Development server starts
- [ ] ✅ Admin panel loads and login works
- [ ] ✅ Main site loads in browser
- [ ] ✅ Can create courses and modules
- [ ] ✅ Student registration works
- [ ] ✅ Module registration works

## 📚 Next Steps

After successful setup:
1. **Read Instructions**: Review `INSTRUCTIONS.md` for detailed usage
2. **Explore Features**: Try all admin functions
3. **Create Data**: Add real courses and modules
4. **Test Workflows**: Complete student registration process
5. **Customize**: Modify settings as needed

## 🆘 Need Help?

If you encounter issues:
1. **Check this checklist** - ensure all steps completed
2. **Read Instructions**: See `INSTRUCTIONS.md` for detailed troubleshooting
3. **Check logs**: Look for error messages in terminal
4. **Verify versions**: Ensure Python 3.10+ and Django 5.2.5
5. **Recreate environment**: Delete `venv/` folder and start over

---

**Remember**: The virtual environment must be activated every time you work with the project!

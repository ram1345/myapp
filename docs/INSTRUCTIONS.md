# University Registration System - User Manual

## 🎓 System Overview
The University Registration System is a comprehensive web application for managing university course registrations, student enrollments, and academic administration. Built with Django, it provides an intuitive interface for students, teachers, and administrators.

## 🔐 Admin Access & Credentials

### Default Admin Account
- **Username**: `admin`
- **Password**: `admin123`
- **Access URL**: `http://127.0.0.1:8000/admin/`

### Creating New Admin Users
1. Login to Django admin with default credentials
2. Go to Users section
3. Click "Add User"
4. Set username, email, and password
5. Check "Staff status" and "Superuser status"
6. Save the user

## 🚀 Getting Started

### 1. Prerequisites Installation

#### Install Python
- **Download Python 3.10+** from [python.org](https://www.python.org/downloads/)
- **Windows**: Check "Add Python to PATH" during installation
- **Linux/Mac**: Python usually comes pre-installed
- **Verify Installation**: `python --version` or `python3 --version`

#### Install Git (Optional)
- **Windows**: Download from [git-scm.com](https://git-scm.com/download/win)
- **Linux**: `sudo apt-get install git` (Ubuntu/Debian) or `sudo yum install git` (CentOS/RHEL)
- **Mac**: `brew install git` (with Homebrew) or download from git-scm.com

### 2. Virtual Environment Setup

#### Create Virtual Environment
```bash
# Navigate to project directory
cd registrationApp

# Create virtual environment
python -m venv venv

# Alternative commands if python doesn't work:
# python3 -m venv venv
# py -m venv venv  # Windows
```

#### Activate Virtual Environment
```bash
# Windows (Command Prompt)
venv\Scripts\activate.bat

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Linux/Mac
source venv/bin/activate

# Verify activation - you should see (venv) at the start of your command prompt
```

#### Deactivate Virtual Environment
```bash
deactivate
```

### 3. Install Dependencies

#### Install Required Packages
```bash
# Make sure virtual environment is activated (venv) should be visible
pip install -r requirements.txt

# If you get permission errors, try:
pip install --user -r requirements.txt

# Alternative if pip doesn't work:
python -m pip install -r requirements.txt
```

#### Verify Installation
```bash
# Check Django version
python -c "import django; print(django.get_version())"

# Check installed packages
pip list
```

### 4. Database Setup

#### Run Migrations
```bash
# Create database tables
python manage.py makemigrations
python manage.py migrate

# Verify database
python manage.py showmigrations
```

#### Create Admin User
```bash
# Option 1: Use setup script (recommended)
python setup_admin.py

# Option 2: Create manually
python manage.py createsuperuser
```

### 5. Start Development Server
```bash
# Start the server
python manage.py runserver

# For specific port
python manage.py runserver 8080

# For external access (be careful in production)
python manage.py runserver 0.0.0.0:8000
```

### 6. Access the System
- **Main Site**: `http://127.0.0.1:8000/`
- **Admin Panel**: `http://127.0.0.1:8000/admin/`
- **Default Login**: `admin` / `admin123`

### 2. Access the System
- **Main Site**: `http://127.0.0.1:8000/`
- **Admin Panel**: `http://127.0.0.1:8000/admin/`
- **Custom Admin Dashboard**: `http://127.0.0.1:8000/admin/dashboard/`

## 🏗️ System Features

### 📚 Course Management
- **Create Courses**: Define new academic programs with categories, duration, and credits
- **Course Categories**: Computer Science, Mathematics, Engineering, Business, Arts, Medicine, Law, Education, Science, Humanities
- **Course Settings**: Set duration (1-6 years), total credits (60-600), active status
- **Student Enrollment**: Track number of students enrolled in each course

### 📖 Module Management
- **Create Modules**: Define individual course modules with credits and descriptions
- **Module Categories**: Computer Science, Mathematics, Engineering, Business, Arts
- **Availability Control**: Enable/disable module registration
- **Course Linking**: Link modules to specific courses or make them available to all
- **Capacity Management**: Set maximum number of students per module

### 👨‍🎓 Student Management
- **Student Profiles**: Complete student information including personal details, contact info, and emergency contacts
- **Course Enrollment**: Students are enrolled in one primary course
- **Photo Upload**: Support for student profile photos
- **Academic History**: Track enrollment date, expected graduation, and academic status

### 📝 Registration System
- **Module Registration**: Students can register for individual modules
- **Status Tracking**: Pending, Approved, Rejected, Waitlisted, Dropped
- **Grade Management**: Record and track student grades
- **Registration History**: Complete audit trail of all registrations

### 🔐 User Authentication
- **User Registration**: New users can create accounts
- **Login/Logout**: Secure authentication system
- **Password Reset**: Email-based password recovery
- **Role-Based Access**: Students, Teachers, and Administrators

## 🌐 Complete URL Reference

### Main Site URLs
- **Home Page**: `http://127.0.0.1:8000/` - Main landing page
- **About Page**: `http://127.0.0.1:8000/about/` - System information
- **Contact Page**: `http://127.0.0.1:8000/contact/` - Contact form

### Authentication URLs
- **User Registration**: `http://127.0.0.1:8000/register/` - New user registration
- **User Login**: `http://127.0.0.1:8000/accounts/login/` - User login page
- **User Logout**: `http://127.0.0.1:8000/accounts/logout/` - User logout
- **Password Reset**: `http://127.0.0.1:8000/accounts/password_reset/` - Password recovery
- **Password Change**: `http://127.0.0.1:8000/accounts/password_change/` - Change password

### Academic URLs
- **Courses List**: `http://127.0.0.1:8000/courses/` - Browse all courses
- **Course Detail**: `http://127.0.0.1:8000/courses/<course_code>/` - Individual course view
- **Modules List**: `http://127.0.0.1:8000/modules/` - Browse all modules
- **Module Detail**: `http://127.0.0.1:8000/modules/<module_code>/` - Individual module view

### Student URLs
- **User Profile**: `http://127.0.0.1:8000/profile/` - Student profile management
- **My Registrations**: `http://127.0.0.1:8000/my-registrations/` - View student's module registrations
- **Module Registration**: `http://127.0.0.1:8000/modules/<module_code>/register/` - Register for a module
- **Module Unregistration**: `http://127.0.0.1:8000/modules/<module_code>/unregister/` - Unregister from a module

### Admin URLs
- **Django Admin**: `http://127.0.0.1:8000/admin/` - Main Django admin interface
- **Admin Dashboard**: `http://127.0.0.1:8000/admin/dashboard/` - Custom admin dashboard
- **Bulk Operations**: `http://127.0.0.1:8000/admin/bulk-operations/` - Mass operations
- **CSV Import**: `http://127.0.0.1:8000/admin/csv-import/` - Data import/export
- **Audit Logs**: `http://127.0.0.1:8000/admin/audit-logs/` - System activity logs
- **Reports**: `http://127.0.0.1:8000/admin/reports/` - Generate reports
- **API Dashboard**: `http://127.0.0.1:8000/admin/api-dashboard/` - API management

### API URLs
- **Modules API**: `http://127.0.0.1:8000/api/modules/` - Get all modules
- **External API**: `http://127.0.0.1:8000/api/external/` - External data integration

### Static & Media URLs
- **Static Files**: `http://127.0.0.1:8000/static/` - CSS, JavaScript, images
- **Media Files**: `http://127.0.0.1:8000/media/` - User uploaded files (photos, documents)

### 📊 Admin Features
- **Django Admin**: Standard Django admin interface for all models
- **Custom Dashboard**: Enhanced admin dashboard with statistics
- **Bulk Operations**: Mass actions on multiple records
- **CSV Import/Export**: Data import and export functionality
- **Audit Logs**: Track all admin actions for compliance
- **Reports**: Generate academic and administrative reports

## 🎯 How to Use the System

### For Administrators

#### 1. Setting Up the System
1. **Login to Admin**: Use `http://127.0.0.1:8000/admin/`
2. **Create Courses**: Go to Courses → Add Course
   - Enter course name, code, category, description
   - Set duration and total credits
   - Save the course

3. **Create Modules**: Go to Modules → Add Module
   - Enter module name, code, category, description
   - Set credit value and capacity
   - Link to specific courses if needed
   - Save the module

4. **Create User Groups**: Go to Groups → Add Group
   - Create groups for each course (e.g., "Course_CS", "Course_MATH")
   - Assign appropriate permissions

#### 2. Managing Students
1. **Create Users**: Go to Users → Add User
   - Set username, email, and password
   - Check "is_student" for student accounts
   - Save the user

2. **Create Student Profiles**: Go to Students → Add Student
   - Link to the user account
   - Assign to a course
   - Fill in personal and contact information
   - Upload student photo if available

3. **Manage Enrollments**: Go to Students
   - View all enrolled students
   - Track enrollment dates and graduation expectations
   - Monitor student status

#### 3. Module Registration Management
1. **View Registrations**: Go to Registrations
   - See all module registrations
   - Filter by status, module, or student
   - Track registration dates and grades

2. **Approve/Reject Registrations**: 
   - Select registrations to approve or reject
   - Use bulk actions for multiple registrations
   - Add notes for rejected registrations

3. **Grade Management**: 
   - Enter grades for completed modules
   - Update registration status
   - Track academic progress

#### 4. Using Custom Admin Features
1. **Dashboard**: `http://127.0.0.1:8000/admin/dashboard/`
   - View system statistics
   - Quick access to common actions
   - Monitor system health

2. **Bulk Operations**: `http://127.0.0.1:8000/admin/bulk-operations/`
   - Mass activate/deactivate courses
   - Bulk approve registrations
   - Export data in various formats

3. **CSV Import**: `http://127.0.0.1:8000/admin/csv-import/`
   - Import student data from CSV files
   - Import course and module information
   - Batch registration processing

4. **Audit Logs**: `http://127.0.0.1:8000/admin/audit-logs/`
   - Track all admin actions
   - Monitor user activity
   - Compliance reporting

5. **Reports**: `http://127.0.0.1:8000/admin/reports/`
   - Generate enrollment reports
   - Academic performance analytics
   - Course completion statistics

### For Students

#### 1. Account Creation
1. **Register**: Go to `http://127.0.0.1:8000/register/`
2. **Fill Form**: Enter personal information, username, and password
3. **Verify Email**: Check email for verification (if enabled)
4. **Login**: Use credentials to access the system

#### 2. Course Enrollment
1. **Login**: Access your account
2. **View Courses**: Browse available courses
3. **Select Course**: Choose your primary course of study
4. **Complete Profile**: Fill in additional personal information

#### 3. Module Registration
1. **Browse Modules**: View available modules for your course
2. **Check Availability**: Verify module capacity and prerequisites
3. **Register**: Click "Register" for desired modules
4. **Track Status**: Monitor registration approval status
5. **View Grades**: Check grades for completed modules

#### 4. Profile Management
1. **Update Information**: Modify personal details and contact info
2. **Upload Photo**: Add or change profile picture
3. **View History**: Check registration and academic history
4. **Track Progress**: Monitor credits earned and graduation requirements

### For Teachers

#### 1. Access Management
1. **Admin Login**: Use admin credentials to access system
2. **User Management**: Create and manage student accounts
3. **Course Oversight**: Monitor course enrollments and progress

#### 2. Academic Management
1. **Grade Entry**: Record student grades for modules
2. **Registration Approval**: Approve or reject student registrations
3. **Progress Monitoring**: Track student academic progress
4. **Report Generation**: Create academic performance reports

## 📊 Data Management

### Import/Export Features
- **CSV Export**: Export all data in CSV format
- **Bulk Import**: Import student and course data from CSV
- **Data Backup**: Regular database backups
- **Audit Trail**: Complete history of all changes

### Reporting Capabilities
- **Enrollment Reports**: Course and module enrollment statistics
- **Academic Reports**: Student performance and grade analysis
- **Administrative Reports**: System usage and user activity
- **Custom Reports**: Generate reports based on specific criteria

## 🔧 System Configuration

### Settings Management
- **Database**: SQLite (default) or MySQL/PostgreSQL
- **Media Files**: Student photos and documents
- **Static Files**: CSS, JavaScript, and images
- **Email**: Configure SMTP for password reset functionality

### Security Features
- **User Authentication**: Secure login system
- **Password Policies**: Strong password requirements
- **Session Management**: Secure session handling
- **Permission System**: Role-based access control

## 🚨 Troubleshooting

### Virtual Environment Issues

#### 1. Virtual Environment Not Activating
```bash
# Windows - Try these commands:
venv\Scripts\activate.bat
venv\Scripts\Activate.ps1
.\venv\Scripts\Activate.ps1

# Linux/Mac - Check if file exists:
ls -la venv/bin/activate
source venv/bin/activate

# If activation script doesn't exist, recreate virtual environment:
rm -rf venv
python -m venv venv
```

#### 2. Python Command Not Found
```bash
# Windows - Try:
py --version
python3 --version

# Linux/Mac - Try:
python3 --version
which python3

# Install Python if needed:
# Windows: Download from python.org
# Linux: sudo apt-get install python3 python3-venv
# Mac: brew install python3
```

#### 3. Pip Installation Errors
```bash
# Upgrade pip first:
python -m pip install --upgrade pip

# Install with user flag:
pip install --user -r requirements.txt

# Alternative installation:
python -m pip install -r requirements.txt

# If you get SSL errors:
pip install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt
```

#### 4. Permission Errors
```bash
# Windows - Run as Administrator
# Linux/Mac - Use sudo or fix permissions:
sudo chown -R $USER:$USER venv/
chmod +x venv/bin/activate
```

### System Issues
1. **Admin Access Denied**: Verify username/password and staff status
2. **Import Errors**: Check CSV format and required fields
3. **Photo Upload Issues**: Verify media directory permissions
4. **Database Errors**: Run migrations and check database connection

### Support
- **Documentation**: Refer to this manual
- **Admin Panel**: Use Django admin for system management
- **Logs**: Check audit logs for system activity
- **Backup**: Regular database backups recommended

## 📈 System Benefits

### For Administrators
- **Efficient Management**: Streamlined course and student management
- **Data Control**: Complete control over academic data
- **Reporting**: Comprehensive reporting and analytics
- **Compliance**: Audit trails and data integrity

### For Students
- **Easy Registration**: Simple module registration process
- **Progress Tracking**: Monitor academic progress
- **Profile Management**: Maintain personal information
- **Accessibility**: 24/7 access to registration system

### For Teachers
- **Student Oversight**: Monitor student progress and performance
- **Grade Management**: Efficient grade entry and tracking
- **Academic Support**: Tools for student success
- **Reporting**: Generate academic performance reports

## 🔮 Future Enhancements

### Planned Features
- **Mobile App**: Native mobile application
- **API Integration**: Third-party system integration
- **Advanced Analytics**: Machine learning insights
- **Multi-language Support**: Internationalization
- **Payment Integration**: Online fee payment system
- **Notification System**: Email and SMS alerts

### Scalability
- **Cloud Deployment**: AWS/Azure hosting support
- **Load Balancing**: High-traffic handling
- **Database Optimization**: Performance improvements
- **Caching**: Redis integration for speed

---

**Note**: This system is designed for educational institutions and can be customized based on specific requirements. For technical support or customization requests, contact your system administrator.

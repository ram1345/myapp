# University Registration System

A comprehensive Django-based web application for university course registration, student management, and academic administration. Built with Django 5.2.5, this system provides an intuitive interface for students, teachers, and administrators to manage academic programs, module registrations, and student enrollments.

## 🎯 Quick Start

### Default Admin Access
- **Username**: `admin`
- **Password**: `admin123`
- **Admin Panel**: `http://127.0.0.1:8000/admin/`
- **Main Site**: `http://127.0.0.1:8000/`

### Quick Setup
```bash
# Navigate to project directory
cd registrationApp

# Activate virtual environment
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate     # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create default admin user and sample data
python setup_admin.py

# Start development server
python manage.py runserver
```

## 🏗️ System Features

### 📚 Course Management
- **Academic Programs**: Create and manage degree programs with categories, duration, and credit requirements
- **Course Categories**: Computer Science, Mathematics, Engineering, Business, Arts, Medicine, Law, Education, Science, Humanities
- **Program Settings**: Configure duration (1-6 years), total credits (60-600), and active status
- **Student Enrollment**: Track number of students enrolled in each course
- **Group Management**: Automatic Django group creation for each course

### 📖 Module Management
- **Academic Modules**: Define individual course modules with credits and descriptions
- **Module Categories**: Computer Science, Mathematics, Engineering, Business, Arts
- **Availability Control**: Enable/disable module registration as needed
- **Course Linking**: Link modules to specific courses or make them available to all
- **Capacity Management**: Set maximum number of students per module with real-time tracking

### 👨‍🎓 Student Management
- **Complete Profiles**: Comprehensive student information including personal details, contact info, and emergency contacts
- **Course Enrollment**: Students are enrolled in one primary course of study
- **Photo Upload**: Support for student profile photos with organized storage
- **Academic History**: Track enrollment date, expected graduation, and academic status
- **Progress Tracking**: Monitor credits earned and graduation requirements

### 📝 Registration System
- **Module Registration**: Students can register for individual modules within their course
- **Status Tracking**: Pending, Approved, Rejected, Waitlisted, Dropped
- **Grade Management**: Record and track student grades for completed modules
- **Registration History**: Complete audit trail of all registrations and changes
- **Capacity Monitoring**: Real-time tracking of available spots in modules

### 🔐 User Authentication & Security
- **User Registration**: New users can create accounts with validation
- **Login/Logout**: Secure authentication system with session management
- **Password Reset**: Email-based password recovery system
- **Role-Based Access**: Students, Teachers, and Administrators with appropriate permissions
- **Security Features**: CSRF protection, SQL injection prevention, XSS protection

### 📊 Advanced Admin Features
- **Django Admin**: Standard Django admin interface for all models with enhanced customization
- **Custom Dashboard**: Enhanced admin dashboard with statistics and quick actions
- **Bulk Operations**: Mass actions on multiple records (activate/deactivate, approve/reject)
- **CSV Import/Export**: Comprehensive data import and export functionality
- **Audit Logs**: Track all admin actions for compliance and security
- **Reports Generation**: Academic and administrative reports with analytics
- **User Management**: Complete user account management and permission control

## Technology Stack

- **Backend**: Django 5.2.5
- **Database**: MySQL
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Authentication**: Django's built-in authentication system
- **API**: Django REST Framework
- **Deployment**: Gunicorn, Python-decouple for environment management

## 🚀 Installation & Setup

### Prerequisites
- **Python 3.10+** - Download from [python.org](https://www.python.org/downloads/)
- **pip** - Usually comes with Python
- **venv** - Python virtual environment module
- **SQLite** (default) or MySQL/PostgreSQL (optional)

### 1. Environment Setup

#### Install Python
```bash
# Windows: Download installer from python.org (check "Add to PATH")
# Linux: sudo apt-get install python3 python3-venv
# Mac: brew install python3

# Verify installation
python --version
# or
python3 --version
```

#### Create Virtual Environment
```bash
# Navigate to project directory
cd registrationApp

# Create virtual environment
python -m venv venv

# Alternative commands if needed:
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

# Verify activation - you should see (venv) in your prompt
```

#### Install Python Dependencies
```bash
# Make sure virtual environment is activated
pip install -r requirements.txt

# If you get permission errors:
pip install --user -r requirements.txt

# Alternative installation:
python -m pip install -r requirements.txt
```

#### Database Setup (Optional - SQLite is default)
```sql
-- For MySQL/PostgreSQL (optional)
CREATE DATABASE registrationdb;
CREATE USER 'django'@'localhost' IDENTIFIED BY 'StrongP@ssword123';
GRANT ALL PRIVILEGES ON registrationdb.* TO 'django'@'localhost';
FLUSH PRIVILEGES;
```

### 2. Configuration

#### Environment Variables (Optional)
Create a `.env` file in the project root for custom settings:
```env
SECRET_KEY=supersecretkey123
DEBUG=True
DB_NAME=registrationdb
DB_USER=django
DB_PASSWORD=StrongP@ssword123
DB_HOST=localhost
DB_PORT=3306
```

### 3. Database Migration
```bash
# Create and apply migrations
python manage.py makemigrations
python manage.py migrate

# Create default admin user and sample data
python setup_admin.py

# Alternative: Create custom superuser
python manage.py createsuperuser
```

### 4. Run Development Server
```bash
python manage.py runserver
```

Access the application at: http://127.0.0.1:8000/

## 📖 Usage Instructions

### For Administrators
1. **Access Admin Panel**: Navigate to `http://127.0.0.1:8000/admin/`
2. **Login**: Use default credentials `admin` / `admin123`
3. **Create Courses**: Go to Courses → Add Course
4. **Create Modules**: Go to Modules → Add Module
5. **Manage Students**: Go to Students → Add Student
6. **Monitor Registrations**: Go to Registrations

### For Students
1. **Register Account**: Go to `http://127.0.0.1:8000/register/`
2. **Login**: Use your credentials
3. **Browse Courses**: View available academic programs
4. **Register for Modules**: Select and register for desired modules
5. **Track Progress**: Monitor your academic progress and grades

### Custom Admin Features
- **Dashboard**: `http://127.0.0.1:8000/admin/dashboard/`
- **Bulk Operations**: `http://127.0.0.1:8000/admin/bulk-operations/`
- **CSV Import**: `http://127.0.0.1:8000/admin/csv-import/`
- **Audit Logs**: `http://127.0.0.1:8000/admin/audit-logs/`
- **Reports**: `http://127.0.0.1:8000/admin/reports/`

## 🔧 Setup Scripts

### Automatic Setup
The `setup_admin.py` script automatically:
- Creates default admin user (`admin` / `admin123`)
- Sets up basic user groups
- Creates sample courses and modules
- Configures initial system data

### Manual Setup Commands
```bash
# Create superuser manually
python manage.py createsuperuser

# Populate sample data
python manage.py populate_courses
python manage.py populate_modules
python manage.py populate_pages
```

## Project Structure

```
registrationApp/
├── registrationApp/          # Main Django project
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py              # WSGI configuration
├── registration/            # Main app
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Form classes
│   ├── admin.py             # Admin interface
│   ├── urls.py              # App URL patterns
│   └── templates/           # HTML templates
│       └── registration/
│           ├── base.html    # Base template
│           ├── home.html    # Home page
│           ├── modules.html # Modules listing
│           ├── profile.html # User profile
│           ├── register.html # Registration form
│           ├── contact.html # Contact page
│           └── about.html   # About page
├── static/                  # Static files (CSS, JS, images)
├── media/                   # User uploaded files
├── requirements.txt         # Python dependencies
├── Procfile                # Heroku deployment
├── app.yaml                # Google Cloud deployment
└── README.md               # This file
```

## 🗄️ Database Models

### User Model (Custom)
- `username`, `email`, `password`: Standard authentication fields
- `is_student`, `is_teacher`: Role-based access control
- `phone_number`: Contact information
- `date_joined`: Account creation timestamp

### Course Model
- `name`, `code`: Course name and unique identifier
- `category`: Academic category (CS, MATH, ENG, BUS, ART, MED, LAW, EDU, SCI, HUM)
- `description`: Detailed course description
- `duration_years`: Program duration (1-6 years)
- `total_credits`: Total credits required for graduation (60-600)
- `is_active`: Course availability status
- `created_at`, `updated_at`: Timestamps

### Module Model
- `name`, `code`: Module name and unique identifier
- `credit`: Credit hours for the module
- `category`: Academic category (CS, MATH, ENG, BUS, ART)
- `description`: Module description
- `availability`: Registration availability status
- `courses_allowed`: Maximum number of students
- `courses`: Many-to-many relationship with courses
- `created_at`, `updated_at`: Timestamps

### Student Model
- `user`: One-to-one relationship with Django User
- `student_id`: Unique student identifier (auto-generated UUID)
- `course`: Foreign key to Course (one course per student)
- `date_of_birth`, `gender`: Personal information
- `address`, `city`, `state`, `postal_code`, `country`: Contact details
- `phone`, `emergency_contact`, `emergency_phone`: Emergency information
- `photo`: Profile photo upload
- `bio`: Student biography
- `enrollment_date`, `expected_graduation`: Academic timeline
- `is_active`: Student status
- `created_at`, `updated_at`: Timestamps

### Registration Model
- `student`: Foreign key to Student
- `module`: Foreign key to Module
- `status`: Registration status (P, A, R, W, D)
- `grade`: Student grade for the module
- `registration_date`: Registration timestamp
- `last_modified`: Last update timestamp
- `notes`: Additional notes or comments

### PageContent Model
- `page`: Page identifier (home, about, contact, modules_list)
- `title`: Page title
- `content`: Page content (HTML/text)
- `last_updated`: Content update timestamp

### AdminAuditLog Model
- `admin_user`: Admin user who performed the action
- `action`: Action type (CREATE, UPDATE, DELETE, VIEW)
- `model_name`: Model being affected
- `object_id`, `object_repr`: Object details
- `timestamp`: Action timestamp
- `ip_address`: Admin user's IP address

## 🎛️ Admin Interface Features

### Standard Django Admin
- **User Management**: Create, edit, and manage user accounts
- **Course Administration**: Manage academic programs and settings
- **Module Control**: Configure modules and availability
- **Student Records**: Complete student information management
- **Registration Oversight**: Monitor and manage module registrations
- **Content Management**: Update static page content
- **Audit Logging**: Track all administrative actions

### Custom Admin Features
- **Enhanced Dashboard**: `http://127.0.0.1:8000/admin/dashboard/`
  - System statistics and overview
  - Quick access to common actions
  - Real-time system monitoring

- **Bulk Operations**: `http://127.0.0.1:8000/admin/bulk-operations/`
  - Mass activate/deactivate courses
  - Bulk approve/reject registrations
  - Export data in various formats

- **CSV Import/Export**: `http://127.0.0.1:8000/admin/csv-import/`
  - Import student data from CSV files
  - Import course and module information
  - Batch registration processing

- **Audit Logs**: `http://127.0.0.1:8000/admin/audit-logs/`
  - Complete admin action history
  - User activity monitoring
  - Compliance and security reporting

- **Reports**: `http://127.0.0.1:8000/admin/reports/`
  - Enrollment statistics
  - Academic performance analytics
  - Course completion reports

## API Endpoints

### Available Endpoints
- `GET /api/modules/` - List all available modules
- `GET /api/external/` - Fetch external API data

### Example API Response
```json
{
  "modules": [
    {
      "id": 1,
      "code": "CS101",
      "name": "Introduction to Computer Science",
      "category": "CS",
      "credit": 3,
      "description": "Fundamental concepts...",
      "courses_allowed": 50
    }
  ]
}
```

## Deployment

### Local Testing
```bash
# Collect static files
python manage.py collectstatic --noinput

# Test with Gunicorn
gunicorn registrationApp.wsgi
```

### Production Deployment

#### Environment Variables for Production
```env
SECRET_KEY=your-production-secret-key
DEBUG=False
DB_NAME=azuredb
DB_USER=azureuser@cbpdb123
DB_PASSWORD=YourAzurePassword!
DB_HOST=cbpdb123.mysql.database.azure.com
DB_PORT=3306
```

#### Azure VM Deployment
1. Upload code to Azure VM
2. Install dependencies: `pip install -r requirements.txt`
3. Configure environment variables
4. Run migrations: `python manage.py migrate`
5. Collect static files: `python manage.py collectstatic --noinput`
6. Start with Gunicorn: `gunicorn registrationApp.wsgi`

## Testing

### Manual Testing Checklist
- [ ] User registration and login
- [ ] Profile creation and updates
- [ ] Module browsing and search
- [ ] Module registration/unregistration
- [ ] Form validation
- [ ] Responsive design
- [ ] API endpoints
- [ ] Admin interface

## Security Features

- CSRF protection on all forms
- SQL injection prevention through Django ORM
- XSS protection through template escaping
- Secure password handling
- Environment variable management
- Input validation and sanitization

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is developed for educational purposes.

## Team Information

### Team Members and Contributions

**C4055929 - Ramanjaneyulu Reddy Avuduri**
- Module model and admin configuration
- Home page view and template
- Module registration functionality
- Module search form
- About page template
- Sample data population command
- Base template and overall project structure

**34040327 - Saranya Ganipisetty**
- Student model and admin configuration
- User registration view and form
- Module unregistration functionality
- User registration template

**34043060 - Prabhjot Kaur**
- Registration model and admin configuration
- User profile view and form
- External API integration
- User profile template

**C4056985 - Alamuri Pavan Kumar Reddy**
- Modules listing view and template
- Contact form and template
- API endpoints for modules
- Search and pagination functionality

**Project**: University Registration System  
**Course**: Web Development with Django

## 📚 Documentation

### User Manual
- **Complete Instructions**: See `INSTRUCTIONS.md` for detailed usage guide
- **Feature Overview**: Comprehensive system features and capabilities
- **Step-by-step Guides**: Detailed instructions for all user types
- **Troubleshooting**: Common issues and solutions

### Quick Reference
- **Admin Access**: `admin` / `admin123`
- **Main URLs**: 
  - Site: `http://127.0.0.1:8000/`
  - Admin: `http://127.0.0.1:8000/admin/`
  - Dashboard: `http://127.0.0.1:8000/admin/dashboard/`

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

## 🆘 Support & Troubleshooting

### Virtual Environment Issues

#### 1. Virtual Environment Not Activating
```bash
# Windows PowerShell - Set execution policy:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1

# Windows Command Prompt:
venv\Scripts\activate.bat

# Linux/Mac - Check permissions:
ls -la venv/bin/activate
chmod +x venv/bin/activate
source venv/bin/activate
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

# SSL errors (corporate networks):
pip install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### System Issues
1. **Admin Access Denied**: Verify username/password and staff status
2. **Import Errors**: Check CSV format and required fields
3. **Photo Upload Issues**: Verify media directory permissions
4. **Database Errors**: Run migrations and check database connection

### Getting Help
- **Documentation**: Refer to `INSTRUCTIONS.md` for detailed guidance
- **Admin Panel**: Use Django admin for system management
- **Logs**: Check audit logs for system activity
- **Setup Script**: Run `python setup_admin.py` for automatic configuration

### Contact Information
For technical support or questions, please contact:
- Email: ramanjiavuduri.123@gmail.com
- Phone: +44 7887176719

---

**Note**: This application is designed for educational purposes and should be properly configured for production use with appropriate security measures. The default admin credentials should be changed in production environments. 

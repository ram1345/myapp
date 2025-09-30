# 🌐 Complete URL Reference Guide

## 🏠 Main Site URLs

| URL | Description | Access Level |
|-----|-------------|--------------|
| `http://127.0.0.1:8000/` | **Home Page** - Main landing page | Public |
| `http://127.0.0.1:8000/about/` | **About Page** - System information | Public |
| `http://127.0.0.1:8000/contact/` | **Contact Page** - Contact form | Public |

## 🔐 Authentication URLs

| URL | Description | Access Level |
|-----|-------------|--------------|
| `http://127.0.0.1:8000/register/` | **User Registration** - New user registration | Public |
| `http://127.0.0.1:8000/accounts/login/` | **User Login** - User login page | Public |
| `http://127.0.0.1:8000/accounts/logout/` | **User Logout** - User logout | Authenticated |
| `http://127.0.0.1:8000/accounts/password_reset/` | **Password Reset** - Password recovery | Public |
| `http://127.0.0.1:8000/accounts/password_reset/done/` | **Password Reset Done** - Confirmation page | Public |
| `http://127.0.0.1:8000/accounts/reset/<uidb64>/<token>/` | **Password Reset Confirm** - Set new password | Public |
| `http://127.0.0.1:8000/accounts/reset/done/` | **Password Reset Complete** - Success page | Public |
| `http://127.0.0.1:8000/accounts/password_change/` | **Password Change** - Change password | Authenticated |
| `http://127.0.0.1:8000/accounts/password_change/done/` | **Password Change Done** - Confirmation | Authenticated |

## 📚 Academic URLs

| URL | Description | Access Level |
|-----|-------------|--------------|
| `http://127.0.0.1:8000/courses/` | **Courses List** - Browse all courses | Public |
| `http://127.0.0.1:8000/courses/<course_code>/` | **Course Detail** - Individual course view | Public |
| `http://127.0.0.1:8000/modules/` | **Modules List** - Browse all modules | Public |
| `http://127.0.0.1:8000/modules/<module_code>/` | **Module Detail** - Individual module view | Public |

## 👨‍🎓 Student URLs

| URL | Description | Access Level |
|-----|-------------|--------------|
| `http://127.0.0.1:8000/profile/` | **User Profile** - Student profile management | Authenticated Students |
| `http://127.0.0.1:8000/my-registrations/` | **My Registrations** - View student's module registrations | Authenticated Students |
| `http://127.0.0.1:8000/modules/<module_code>/register/` | **Module Registration** - Register for a module | Authenticated Students |
| `http://127.0.0.1:8000/modules/<module_code>/unregister/` | **Module Unregistration** - Unregister from a module | Authenticated Students |

## 🛠️ Admin URLs

| URL | Description | Access Level |
|-----|-------------|--------------|
| `http://127.0.0.1:8000/admin/` | **Django Admin** - Main Django admin interface | Staff Users |
| `http://127.0.0.1:8000/admin/dashboard/` | **Admin Dashboard** - Custom admin dashboard | Staff Users |
| `http://127.0.0.1:8000/admin/bulk-operations/` | **Bulk Operations** - Mass operations | Staff Users |
| `http://127.0.0.1:8000/admin/csv-import/` | **CSV Import** - Data import/export | Staff Users |
| `http://127.0.0.1:8000/admin/audit-logs/` | **Audit Logs** - System activity logs | Staff Users |
| `http://127.0.0.1:8000/admin/reports/` | **Reports** - Generate reports | Staff Users |
| `http://127.0.0.1:8000/admin/api-dashboard/` | **API Dashboard** - API management | Staff Users |

## 🔌 API URLs

| URL | Description | Access Level |
|-----|-------------|--------------|
| `http://127.0.0.1:8000/api/modules/` | **Modules API** - Get all modules | Public |
| `http://127.0.0.1:8000/api/external/` | **External API** - External data integration | Public |

## 📁 Static & Media URLs

| URL | Description | Access Level |
|-----|-------------|--------------|
| `http://127.0.0.1:8000/static/` | **Static Files** - CSS, JavaScript, images | Public |
| `http://127.0.0.1:8000/media/` | **Media Files** - User uploaded files (photos, documents) | Public |

## 🎯 Quick Access URLs

### For Students
- **Start Here**: `http://127.0.0.1:8000/`
- **Register**: `http://127.0.0.1:8000/register/`
- **Login**: `http://127.0.0.1:8000/accounts/login/`
- **Browse Modules**: `http://127.0.0.1:8000/modules/`
- **My Profile**: `http://127.0.0.1:8000/profile/`

### For Administrators
- **Admin Panel**: `http://127.0.0.1:8000/admin/`
- **Dashboard**: `http://127.0.0.1:8000/admin/dashboard/`
- **Bulk Operations**: `http://127.0.0.1:8000/admin/bulk-operations/`
- **Reports**: `http://127.0.0.1:8000/admin/reports/`

### For Teachers
- **Admin Access**: `http://127.0.0.1:8000/admin/`
- **Student Management**: `http://127.0.0.1:8000/admin/registration/student/`
- **Grade Entry**: `http://127.0.0.1:8000/admin/registration/registration/`

## 📱 URL Parameters

### Dynamic URLs
- **Course Detail**: Replace `<course_code>` with actual course code (e.g., `CS101`)
- **Module Detail**: Replace `<module_code>` with actual module code (e.g., `MATH101`)
- **Password Reset**: Replace `<uidb64>` and `<token>` with values from email

### Example URLs
- `http://127.0.0.1:8000/courses/CS101/` - Computer Science Course
- `http://127.0.0.1:8000/modules/MATH101/` - Mathematics Module
- `http://127.0.0.1:8000/modules/CS101/register/` - Register for CS101 module

## 🔒 Access Control

### Public Access
- Home page, About, Contact
- Course and Module listings
- User registration and login
- Password reset pages

### Authenticated Users Only
- User profile management
- Module registration/unregistration
- Personal registration history

### Staff Users Only
- All admin interfaces
- Custom admin features
- System management tools

### Superuser Only
- User management
- System configuration
- Advanced admin features

---

**Note**: All URLs are relative to `http://127.0.0.1:8000/` when running locally. For production, replace with your actual domain.

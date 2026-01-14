# 🚀 ALL RUN COMMANDS - COLLEGE MANAGEMENT SYSTEM

## 📋 QUICK COMMAND REFERENCE

### INITIAL SETUP (First Time Only)

```bash
# 1. Navigate to project folder
cd c:\Users\hari\Desktop\proj2\college_management

# 2. Create virtual environment
py -m venv venv

# 3. Activate virtual environment (Windows)
.\venv\Scripts\Activate.ps1

# 4. Activate virtual environment (Linux/Mac)
source venv/bin/activate

# 5. Install dependencies
pip install -r requirements.txt

# 6. Create database migrations for core app
python manage.py makemigrations core

# 7. Apply all migrations
python manage.py migrate

# 8. Create admin superuser
python manage.py createsuperuser

# 9. Start development server
python manage.py runserver
```

---

## 🎯 DAILY COMMANDS

### To Run the Server (After First Setup)

```bash
# Navigate to project
cd c:\Users\hari\Desktop\proj2\college_management

# Activate venv
.\venv\Scripts\Activate.ps1

# Run server
python manage.py runserver
```

### To Access Application

```
Open browser: http://127.0.0.1:8000/
Admin Panel: http://127.0.0.1:8000/admin/
```

---

## 🔧 IMPORTANT MANAGEMENT COMMANDS

### Database Commands

```bash
# Create migrations (after model changes)
python manage.py makemigrations

# Create migrations for specific app
python manage.py makemigrations core

# Apply pending migrations
python manage.py migrate

# Show all migrations
python manage.py showmigrations

# Unapply migrations (dangerous!)
python manage.py migrate core 0001

# Remove all data (reset database)
python manage.py flush
```

### User & Admin Commands

```bash
# Create superuser
python manage.py createsuperuser

# Create another superuser
python manage.py createsuperuser --username=admin2

# Change password
python manage.py changepassword admin

# List users (Django shell)
python manage.py shell

# In the shell:
from django.contrib.auth.models import User
User.objects.all()  # List all users
User.objects.get(username='admin')  # Get specific user
```

### Shell & Testing

```bash
# Interactive Django shell
python manage.py shell

# Run management command
python manage.py <command>

# Get help on any command
python manage.py <command> --help

# Run specific management command with options
python manage.py runserver 0.0.0.0:8000
```

### Static Files

```bash
# Collect static files (for production)
python manage.py collectstatic

# Collect without asking for confirmation
python manage.py collectstatic --noinput

# Find duplicate files
python manage.py findstatic file.css
```

### Server Commands

```bash
# Run on different port
python manage.py runserver 8080

# Run on different host
python manage.py runserver 0.0.0.0:8000

# Run with auto-reload disabled
python manage.py runserver --noreload

# Run in production-like mode
python manage.py runserver --insecure
```

---

## 🧪 TESTING & DEBUGGING

```bash
# Run Django system checks
python manage.py check

# Create test database and run tests
python manage.py test

# Run specific app tests
python manage.py test core

# Run specific test class
python manage.py test core.tests.StudentTestCase

# Run with verbose output
python manage.py test --verbosity=2

# Generate SQL without executing
python manage.py sqlmigrate core 0001

# Show SQL for all models
python manage.py sqlall
```

---

## 📦 DEPENDENCY MANAGEMENT

```bash
# Install packages
pip install -r requirements.txt

# Install specific package
pip install Django==4.2.8

# Install latest version
pip install --upgrade Django

# Freeze installed packages
pip freeze > requirements.txt

# Show installed packages
pip list

# Show package info
pip show Django

# Uninstall package
pip uninstall Django

# Check for outdated packages
pip list --outdated

# Upgrade pip
python -m pip install --upgrade pip
```

---

## 🎨 DEVELOPMENT COMMANDS

### Code Quality

```bash
# Check for errors/warnings
python manage.py check

# Check specific app
python manage.py check core

# Generate migration for changes
python manage.py makemigrations

# Run migrations
python manage.py migrate

# Show pending migrations
python manage.py showmigrations --plan
```

### Database Inspection

```bash
# Connect to database shell (SQLite)
python manage.py dbshell

# In SQLite shell:
# .tables                    - Show tables
# .schema                    - Show schema
# SELECT * FROM core_student;  - Query data
# .quit                      - Exit
```

---

## 🌐 SPECIAL ADMIN COMMANDS

### Via Django Admin Shell

```bash
# Open Django shell
python manage.py shell

# Then run Python:
from django.contrib.auth.models import User

# Create user
User.objects.create_user('newuser', 'user@example.com', 'password123')

# Make user staff
user = User.objects.get(username='newuser')
user.is_staff = True
user.save()

# Make user superuser
user.is_superuser = True
user.save()

# Delete user
User.objects.filter(username='newuser').delete()

# List all users
for user in User.objects.all():
    print(user.username, user.is_staff, user.is_superuser)

# Exit shell
exit()
```

---

## 🔐 SECURITY COMMANDS

```bash
# Change SECRET_KEY in production
# Edit settings.py and regenerate SECRET_KEY

# Create secure password
python manage.py shell
from django.contrib.auth.hashers import make_password
make_password('mypassword')

# Reset admin password
python manage.py shell
from django.contrib.auth.models import User
user = User.objects.get(username='admin')
user.set_password('newpassword123')
user.save()
```

---

## 📊 DATA INSPECTION COMMANDS

```bash
# Count records
python manage.py shell
from core.models import Student, Course, Enrollment
print(Student.objects.count())
print(Course.objects.count())
print(Enrollment.objects.count())

# Get all students
students = Student.objects.all()
for student in students:
    print(student.name, student.roll_number)

# Filter students
cs_students = Student.objects.filter(gender='M')
print(cs_students.count())

# Get specific student
student = Student.objects.get(roll_number='CS001')
print(student.name)

# Get student enrollments
for enrollment in student.enrollment_set.all():
    print(enrollment.course.name, enrollment.grade)
```

---

## 🛠️ TROUBLESHOOTING COMMANDS

```bash
# Check Django version
python -m django --version

# Check Python version
python --version

# Verify venv is active
which python  # Linux/Mac
where python  # Windows

# Check installed Django apps
python manage.py shell
from django.apps import apps
for app in apps.get_app_configs():
    print(app.name)

# Clear Django cache
python manage.py shell
from django.core.cache import cache
cache.clear()

# Reset migrations (DANGEROUS - backup first!)
python manage.py migrate core zero
python manage.py migrate core
```

---

## 🚀 PRODUCTION DEPLOYMENT COMMANDS

```bash
# Collect static files
python manage.py collectstatic --noinput

# Create production database backup
python manage.py dumpdata > backup.json

# Restore from backup
python manage.py loaddata backup.json

# Run with Gunicorn (install first: pip install gunicorn)
gunicorn college_management.wsgi

# Run with specific workers
gunicorn -w 4 college_management.wsgi

# Run on custom host:port
gunicorn -b 0.0.0.0:8000 college_management.wsgi
```

---

## 📋 COMMAND CHEAT SHEET (By Category)

### Server Commands
- `python manage.py runserver` - Start dev server
- `python manage.py runserver 8080` - Start on port 8080
- `python manage.py runserver 0.0.0.0:8000` - Start on all interfaces

### Database Commands
- `python manage.py migrate` - Apply migrations
- `python manage.py makemigrations` - Create migrations
- `python manage.py flush` - Clear all data
- `python manage.py dbshell` - Database shell

### Admin Commands
- `python manage.py createsuperuser` - Create admin
- `python manage.py changepassword admin` - Change password
- `python manage.py shell` - Python shell

### Utility Commands
- `python manage.py check` - System checks
- `python manage.py collectstatic` - Collect static files
- `python manage.py test` - Run tests

### Help Commands
- `python manage.py help` - Show all commands
- `python manage.py help runserver` - Help for specific command

---

## 🎯 MINIMAL DAILY WORKFLOW

```bash
# Every day to start development:

# 1. Navigate to project
cd c:\Users\hari\Desktop\proj2\college_management

# 2. Activate environment
.\venv\Scripts\Activate.ps1

# 3. Run server
python manage.py runserver

# 4. Open browser
# http://127.0.0.1:8000/

# 5. When done, stop server with CTRL+C
```

---

## ✅ VERIFICATION COMMANDS

```bash
# Verify project setup
python manage.py check

# Verify models are registered
python manage.py shell
from core.models import Student, Course, Enrollment, Announcement
print("✓ All models loaded")

# Verify database tables exist
python manage.py dbshell
.tables  # Should show core_student, core_course, etc.

# Verify migrations applied
python manage.py showmigrations --plan

# Verify users exist
python manage.py shell
from django.contrib.auth.models import User
print(f"Total users: {User.objects.count()}")
```

---

## 📝 COMMON TASK COMMANDS

### Add Test Data
```bash
python manage.py shell

from core.models import Student, Course
from datetime import date

# Add student
Student.objects.create(
    name="John Doe",
    email="john@college.com",
    roll_number="CS001",
    phone="9876543210",
    gender="M",
    date_of_birth=date(2000, 1, 15),
    address="123 Main St"
)

# Add course
Course.objects.create(
    code="CS101",
    name="Python Programming",
    description="Learn Python basics",
    credits=3,
    instructor="Dr. Smith"
)

exit()
```

### Backup Database
```bash
# Create backup
python manage.py dumpdata > backup_$(date +%Y%m%d).json

# Restore backup
python manage.py loaddata backup_20260114.json
```

---

## 🎓 LEARNING RESOURCES

```bash
# View all Django commands
python manage.py help

# Get help for specific command
python manage.py help migrate
python manage.py help runserver
python manage.py help shell

# Django official docs
# https://docs.djangoproject.com/

# Django management commands reference
# https://docs.djangoproject.com/en/4.2/ref/django-admin/
```

---

## ⚡ QUICK REFERENCE TABLE

| Command | Purpose |
|---------|---------|
| `py -m venv venv` | Create virtual environment |
| `.\venv\Scripts\Activate.ps1` | Activate venv (Windows) |
| `pip install -r requirements.txt` | Install dependencies |
| `python manage.py migrate` | Apply database migrations |
| `python manage.py runserver` | Start development server |
| `python manage.py shell` | Open interactive Python shell |
| `python manage.py createsuperuser` | Create admin user |
| `python manage.py check` | Check for errors |
| `python manage.py makemigrations` | Create migrations |
| `python manage.py collectstatic` | Collect static files |

---

**Project: College Management System**
**Status:** ✅ Complete and Running
**Last Updated:** January 14, 2026

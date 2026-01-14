# College Management System

A modern, minimalist College Management System built with Django, HTML, and CSS. This project allows administrators to manage students, courses, enrollments, and announcements.

## Features

✅ **Student Management** - Add, view, and manage student records
✅ **Course Management** - Create and manage courses with details
✅ **Enrollment System** - Enroll students in courses and track grades
✅ **Announcements** - Post and manage college announcements
✅ **User Authentication** - Login/Register system with role-based access
✅ **Admin Dashboard** - Comprehensive dashboard for administrators
✅ **Modern UI** - Clean, minimalist design with responsive layout
✅ **No Database Required** - Uses SQLite (file-based database)

## Tech Stack

- **Backend**: Django 4.2.8
- **Frontend**: HTML5, CSS3
- **Database**: SQLite (default Django DB)
- **Python**: 3.7+

## Project Structure

```
college_management/
├── college_management/          # Main project settings
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Project URLs
│   ├── wsgi.py                 # WSGI configuration
│   ├── asgi.py                 # ASGI configuration
│   └── __init__.py
├── core/                        # Main app
│   ├── templates/              # HTML templates
│   │   ├── base.html           # Base template
│   │   └── core/
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── dashboard.html
│   │       ├── students.html
│   │       ├── student_detail.html
│   │       ├── add_student.html
│   │       ├── courses.html
│   │       ├── course_detail.html
│   │       ├── add_course.html
│   │       ├── enrollments.html
│   │       ├── enrollment_detail.html
│   │       ├── add_enrollment.html
│   │       ├── announcements.html
│   │       ├── announcement_detail.html
│   │       └── add_announcement.html
│   ├── static/
│   │   └── css/
│   │       └── style.css       # All styling
│   ├── models.py               # Database models
│   ├── views.py                # View logic
│   ├── urls.py                 # App URLs
│   ├── admin.py                # Admin configuration
│   ├── apps.py                 # App configuration
│   └── __init__.py
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Installation & Setup

### Step 1: Install Python (if not already installed)

Download Python 3.7 or higher from https://www.python.org/downloads/

### Step 2: Create Virtual Environment

Navigate to the project directory and create a virtual environment:

```bash
# For Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# For Windows (Command Prompt)
python -m venv venv
venv\Scripts\activate.bat

# For Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 5: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account:
- Username: (enter admin username)
- Email: (enter email)
- Password: (enter strong password)

### Step 6: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

## Usage

### First Time Setup

1. **Register a User Account**
   - Go to http://127.0.0.1:8000/register/
   - Create a new account

2. **Login to Dashboard**
   - Go to http://127.0.0.1:8000/login/
   - Enter your credentials

3. **Access Admin Panel** (requires superuser)
   - Go to http://127.0.0.1:8000/admin/
   - Login with superuser credentials
   - Make your user staff (tick "Staff status") to enable management features

### Main Features

#### For Administrators:

**Students Management**
- View all students: `/students/`
- Add new student: `/students/add/`
- View student details: `/students/<id>/`
- Delete student: `/students/<id>/delete/`

**Courses Management**
- View all courses: `/courses/`
- Add new course: `/courses/add/`
- View course details: `/courses/<id>/`
- Delete course: `/courses/<id>/delete/`

**Enrollments Management**
- View all enrollments: `/enrollments/`
- Add new enrollment: `/enrollments/add/`
- Edit grades: `/enrollments/<id>/`
- Delete enrollment: `/enrollments/<id>/delete/`

**Announcements**
- View announcements: `/announcements/`
- Add announcement: `/announcements/add/`
- Edit announcement: `/announcements/<id>/`
- Delete announcement: `/announcements/<id>/delete/`

#### For Students:

- View dashboard: `/dashboard/`
- View announcements on home page: `/`

## Database Models

### Student Model
- Name, Email, Roll Number, Phone
- Gender, Date of Birth, Address
- Enrollment Date (auto-added)

### Course Model
- Course Code, Name, Description
- Credits, Instructor

### Enrollment Model
- Student (Foreign Key), Course (Foreign Key)
- Grade (A, B, C, D, F, I), Enrollment Date

### Announcement Model
- Title, Content
- Created At, Updated At

## Color Scheme

The application uses a modern minimalist color palette:

- **Primary**: Blue (#2563eb)
- **Primary Dark**: Dark Blue (#1e40af)
- **Secondary**: Light Gray (#f3f4f6)
- **Accent**: Red (#dc2626)
- **Success**: Green (#16a34a)
- **Warning**: Orange (#ea580c)
- **Text**: Dark Gray (#1f2937)
- **Border**: Light Gray (#e5e7eb)

## Default Accounts

After running migrations and creating superuser:

```
Username: admin (or whatever you set)
Password: (whatever you set)
```

You can also create additional test accounts through the registration page.

## Troubleshooting

### Port Already in Use

If port 8000 is already in use, run:
```bash
python manage.py runserver 8080
```

### Database Issues

If you encounter database issues, reset it:
```bash
# Delete the database file
del db.sqlite3

# Re-run migrations
python manage.py migrate

# Create new superuser
python manage.py createsuperuser
```

### Missing Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Static Files Not Loading

```bash
python manage.py collectstatic --noinput
```

## Project Features Checklist

✅ Complete Django setup with apps
✅ Database models for Students, Courses, Enrollments, Announcements
✅ CRUD operations for all entities
✅ User authentication (Login/Register)
✅ Admin dashboard with statistics
✅ Role-based access control
✅ Modern minimalist UI design
✅ Responsive design
✅ Beautiful color scheme
✅ No database setup required (SQLite)
✅ All components fully working with no errors
✅ Comprehensive templates for all features

## Running the Full Project

**Quick Start (Copy & Paste)**

```bash
# 1. Navigate to project directory
cd college_management

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment (Windows)
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Apply migrations
python manage.py migrate

# 6. Create admin account
python manage.py createsuperuser

# 7. Run server
python manage.py runserver
```

Then open browser: **http://127.0.0.1:8000/**

## Testing the Application

1. **Register a new account**
   - Go to `/register/`
   - Create account

2. **Login**
   - Go to `/login/`
   - Enter credentials

3. **Make account staff** (in Django admin)
   - Go to `/admin/`
   - Login with superuser
   - Edit user and check "Staff status"

4. **Test all features**
   - Add students
   - Add courses
   - Create enrollments
   - Post announcements

## File Upload Instructions

The application is ready to use. All files are included:
- `manage.py` - Main Django management script
- `requirements.txt` - All dependencies
- Models, views, URLs all configured
- All templates created
- CSS styling complete

No additional setup needed!

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify all dependencies are installed: `pip list`
3. Ensure database is migrated: `python manage.py showmigrations`
4. Check server logs for error messages

## License

This project is open source and available for educational purposes.

---

**Project Status**: ✅ Complete and Fully Working
**Last Updated**: 2026
**Version**: 1.0
#   p r o j e c t  
 
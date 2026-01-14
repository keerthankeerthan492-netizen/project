from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import Student, Course, Enrollment, Announcement


def home(request):
    """Home page"""
    announcements = Announcement.objects.all()[:3]
    context = {
        'announcements': announcements,
        'total_announcements': Announcement.objects.count(),
    }
    return render(request, 'core/home.html', context)


def register(request):
    """User registration"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return redirect('register')
        
        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        except Exception as e:
            messages.error(request, f'Registration failed: {str(e)}')
            return redirect('register')
    
    return render(request, 'core/register.html')


def login_view(request):
    """User login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password!')
            return redirect('login')
    
    return render(request, 'core/login.html')


def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')


@login_required
def dashboard(request):
    """Dashboard"""
    if request.user.is_staff:
        # Admin dashboard
        total_students = Student.objects.count()
        total_courses = Course.objects.count()
        total_enrollments = Enrollment.objects.count()
        recent_announcements = Announcement.objects.all()[:5]
        
        context = {
            'total_students': total_students,
            'total_courses': total_courses,
            'total_enrollments': total_enrollments,
            'recent_announcements': recent_announcements,
            'is_admin': True,
        }
    else:
        # Student dashboard
        recent_announcements = Announcement.objects.all()[:5]
        context = {
            'recent_announcements': recent_announcements,
            'is_admin': False,
        }
    
    return render(request, 'core/dashboard.html', context)


@login_required
def students(request):
    """Student list"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    students = Student.objects.all()
    context = {'students': students}
    return render(request, 'core/students.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def student_detail(request, pk):
    """Student detail and edit"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    student = get_object_or_404(Student, pk=pk)
    enrollments = student.enrollment_set.all()
    
    if request.method == 'POST':
        student.name = request.POST.get('name', student.name)
        student.email = request.POST.get('email', student.email)
        student.phone = request.POST.get('phone', student.phone)
        student.address = request.POST.get('address', student.address)
        student.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('student_detail', pk=pk)
    
    context = {
        'student': student,
        'enrollments': enrollments,
    }
    return render(request, 'core/student_detail.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def add_student(request):
    """Add new student"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    if request.method == 'POST':
        try:
            student = Student.objects.create(
                name=request.POST.get('name'),
                email=request.POST.get('email'),
                roll_number=request.POST.get('roll_number'),
                phone=request.POST.get('phone'),
                gender=request.POST.get('gender'),
                date_of_birth=request.POST.get('date_of_birth'),
                address=request.POST.get('address'),
            )
            messages.success(request, 'Student added successfully!')
            return redirect('student_detail', pk=student.pk)
        except Exception as e:
            messages.error(request, f'Error adding student: {str(e)}')
            return redirect('add_student')
    
    return render(request, 'core/add_student.html')


@login_required
def delete_student(request, pk):
    """Delete student"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    messages.success(request, 'Student deleted successfully!')
    return redirect('students')


@login_required
def courses(request):
    """Course list"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    courses = Course.objects.all()
    context = {'courses': courses}
    return render(request, 'core/courses.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def course_detail(request, pk):
    """Course detail and edit"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    course = get_object_or_404(Course, pk=pk)
    enrollments = course.enrollment_set.all()
    
    if request.method == 'POST':
        course.name = request.POST.get('name', course.name)
        course.description = request.POST.get('description', course.description)
        course.credits = request.POST.get('credits', course.credits)
        course.instructor = request.POST.get('instructor', course.instructor)
        course.save()
        messages.success(request, 'Course updated successfully!')
        return redirect('course_detail', pk=pk)
    
    context = {
        'course': course,
        'enrollments': enrollments,
    }
    return render(request, 'core/course_detail.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def add_course(request):
    """Add new course"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    if request.method == 'POST':
        try:
            course = Course.objects.create(
                code=request.POST.get('code'),
                name=request.POST.get('name'),
                description=request.POST.get('description'),
                credits=request.POST.get('credits'),
                instructor=request.POST.get('instructor'),
            )
            messages.success(request, 'Course added successfully!')
            return redirect('course_detail', pk=course.pk)
        except Exception as e:
            messages.error(request, f'Error adding course: {str(e)}')
            return redirect('add_course')
    
    return render(request, 'core/add_course.html')


@login_required
def delete_course(request, pk):
    """Delete course"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    course = get_object_or_404(Course, pk=pk)
    course.delete()
    messages.success(request, 'Course deleted successfully!')
    return redirect('courses')


@login_required
def enrollments(request):
    """Enrollment list"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    enrollments = Enrollment.objects.all()
    context = {'enrollments': enrollments}
    return render(request, 'core/enrollments.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def enrollment_detail(request, pk):
    """Enrollment detail and edit"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    enrollment = get_object_or_404(Enrollment, pk=pk)
    
    if request.method == 'POST':
        enrollment.grade = request.POST.get('grade', enrollment.grade)
        enrollment.save()
        messages.success(request, 'Enrollment updated successfully!')
        return redirect('enrollment_detail', pk=pk)
    
    context = {'enrollment': enrollment}
    return render(request, 'core/enrollment_detail.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def add_enrollment(request):
    """Add new enrollment"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    if request.method == 'POST':
        try:
            student_id = request.POST.get('student')
            course_id = request.POST.get('course')
            student = Student.objects.get(pk=student_id)
            course = Course.objects.get(pk=course_id)
            
            enrollment = Enrollment.objects.create(
                student=student,
                course=course,
            )
            messages.success(request, 'Enrollment added successfully!')
            return redirect('enrollment_detail', pk=enrollment.pk)
        except Exception as e:
            messages.error(request, f'Error adding enrollment: {str(e)}')
            return redirect('add_enrollment')
    
    students = Student.objects.all()
    courses = Course.objects.all()
    context = {
        'students': students,
        'courses': courses,
    }
    return render(request, 'core/add_enrollment.html', context)


@login_required
def delete_enrollment(request, pk):
    """Delete enrollment"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    enrollment = get_object_or_404(Enrollment, pk=pk)
    enrollment.delete()
    messages.success(request, 'Enrollment deleted successfully!')
    return redirect('enrollments')


@login_required
def announcements(request):
    """Announcement list"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    announcements = Announcement.objects.all()
    context = {'announcements': announcements}
    return render(request, 'core/announcements.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def announcement_detail(request, pk):
    """Announcement detail and edit"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    announcement = get_object_or_404(Announcement, pk=pk)
    
    if request.method == 'POST':
        announcement.title = request.POST.get('title', announcement.title)
        announcement.content = request.POST.get('content', announcement.content)
        announcement.save()
        messages.success(request, 'Announcement updated successfully!')
        return redirect('announcement_detail', pk=pk)
    
    context = {'announcement': announcement}
    return render(request, 'core/announcement_detail.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def add_announcement(request):
    """Add new announcement"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    if request.method == 'POST':
        try:
            announcement = Announcement.objects.create(
                title=request.POST.get('title'),
                content=request.POST.get('content'),
            )
            messages.success(request, 'Announcement added successfully!')
            return redirect('announcement_detail', pk=announcement.pk)
        except Exception as e:
            messages.error(request, f'Error adding announcement: {str(e)}')
            return redirect('add_announcement')
    
    return render(request, 'core/add_announcement.html')


@login_required
def delete_announcement(request, pk):
    """Delete announcement"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied!')
        return redirect('dashboard')
    
    announcement = get_object_or_404(Announcement, pk=pk)
    announcement.delete()
    messages.success(request, 'Announcement deleted successfully!')
    return redirect('announcements')

from django.contrib import admin
from .models import Student, Course, Enrollment, Announcement


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'roll_number', 'email', 'enrollment_date']
    search_fields = ['name', 'roll_number', 'email']
    list_filter = ['enrollment_date', 'gender']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'credits', 'instructor']
    search_fields = ['code', 'name']
    list_filter = ['credits']


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'grade', 'enrollment_date']
    search_fields = ['student__name', 'course__code']
    list_filter = ['grade', 'enrollment_date']


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'updated_at']
    search_fields = ['title', 'content']
    list_filter = ['created_at', 'updated_at']

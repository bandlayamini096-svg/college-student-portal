from django.contrib import admin
from core.models import (
    Student, Faculty, Admin as AdminModel, Subject, Course, 
    Enrollment, Attendance, Marks, FeeStructure, FeePayment, 
    Announcement, PasswordResetToken
)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_number', 'name', 'email', 'branch', 'semester', 'is_active']
    list_filter = ['branch', 'semester', 'is_active', 'created_at']
    search_fields = ['name', 'email', 'roll_number']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'designation', 'department', 'is_active']
    list_filter = ['department', 'designation', 'is_active', 'created_at']
    search_fields = ['name', 'email']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(AdminModel)
class AdminModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'role', 'is_active']
    list_filter = ['role', 'is_active', 'created_at']
    search_fields = ['name', 'email']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['subject_code', 'subject_name', 'branch', 'semester', 'credits']
    list_filter = ['branch', 'semester', 'created_at']
    search_fields = ['subject_code', 'subject_name']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['subject', 'faculty', 'section', 'academic_year', 'total_classes']
    list_filter = ['academic_year', 'section', 'semester', 'created_at']
    search_fields = ['subject__subject_code', 'faculty__name']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'course', 'status', 'academic_year']
    list_filter = ['status', 'academic_year', 'semester', 'enrolled_date']
    search_fields = ['student__roll_number', 'subject__subject_code']
    readonly_fields = ['id', 'enrolled_date', 'updated_at']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'class_date', 'status', 'marked_by']
    list_filter = ['status', 'class_date', 'created_at']
    search_fields = ['student__roll_number', 'course__subject__subject_code']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'total_marks', 'grade', 'academic_year']
    list_filter = ['grade', 'academic_year', 'semester', 'created_at']
    search_fields = ['student__roll_number', 'subject__subject_code']
    readonly_fields = ['id', 'total_marks', 'created_at', 'updated_at']


@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ['branch', 'semester', 'total_fee', 'due_date']
    list_filter = ['branch', 'semester', 'created_at']
    search_fields = ['branch']
    readonly_fields = ['id', 'total_fee', 'created_at', 'updated_at']


@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):
    list_display = ['student', 'amount_paid', 'payment_status', 'payment_date']
    list_filter = ['payment_status', 'payment_date', 'created_at']
    search_fields = ['student__roll_number', 'transaction_id', 'receipt_number']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'target_audience', 'created_by', 'expires_at']
    list_filter = ['target_audience', 'created_at', 'expires_at']
    search_fields = ['title', 'description']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(PasswordResetToken)
class PasswordResetTokenAdmin(admin.ModelAdmin):
    list_display = ['user_id', 'token_type', 'is_used', 'created_at', 'expires_at']
    list_filter = ['token_type', 'is_used', 'created_at']
    readonly_fields = ['id', 'created_at']

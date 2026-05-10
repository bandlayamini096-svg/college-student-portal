from django.db import models
from django.contrib.auth.models import AbstractUser
import bcrypt
from datetime import timedelta
from django.utils import timezone

# ============= User Models =============

class Student(models.Model):
    BRANCHES = [
        ('CSE', 'Computer Science'),
        ('ECE', 'Electronics & Communication'),
        ('ME', 'Mechanical'),
        ('CE', 'Civil'),
        ('EE', 'Electrical'),
    ]
    
    id = models.AutoField(primary_key=True)
    roll_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password_hash = models.CharField(max_length=255)
    branch = models.CharField(max_length=50, choices=BRANCHES)
    semester = models.IntegerField(default=1)
    enrollment_year = models.IntegerField()
    dob = models.DateField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    city = models.CharField(max_length=50, null=True, blank=True)
    pincode = models.CharField(max_length=10, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['roll_number']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.roll_number}"
    
    def set_password(self, password):
        """Hash and set password using bcrypt"""
        salt = bcrypt.gensalt()
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    def check_password(self, password):
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))


class Faculty(models.Model):
    DESIGNATIONS = [
        ('Professor', 'Professor'),
        ('Associate Prof', 'Associate Professor'),
        ('Assistant Prof', 'Assistant Professor'),
    ]
    
    DEPARTMENTS = [
        ('CSE', 'Computer Science'),
        ('ECE', 'Electronics & Communication'),
        ('ME', 'Mechanical'),
        ('CE', 'Civil'),
        ('EE', 'Electrical'),
    ]
    
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password_hash = models.CharField(max_length=255)
    designation = models.CharField(max_length=50, choices=DESIGNATIONS)
    department = models.CharField(max_length=50, choices=DEPARTMENTS)
    qualification = models.CharField(max_length=100, null=True, blank=True)
    experience_years = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['department']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.designation}"
    
    def set_password(self, password):
        """Hash and set password using bcrypt"""
        salt = bcrypt.gensalt()
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    def check_password(self, password):
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))


class Admin(models.Model):
    ROLES = [
        ('SuperAdmin', 'Super Admin'),
        ('Admin', 'Admin'),
        ('Accountant', 'Accountant'),
    ]
    
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    role = models.CharField(max_length=50, choices=ROLES, default='Admin')
    phone = models.CharField(max_length=15, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.role}"
    
    def set_password(self, password):
        """Hash and set password using bcrypt"""
        salt = bcrypt.gensalt()
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    def check_password(self, password):
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))


# ============= Academic Models =============

class Subject(models.Model):
    BRANCHES = [
        ('CSE', 'Computer Science'),
        ('ECE', 'Electronics & Communication'),
        ('ME', 'Mechanical'),
        ('CE', 'Civil'),
        ('EE', 'Electrical'),
    ]
    
    id = models.AutoField(primary_key=True)
    subject_code = models.CharField(max_length=20, unique=True)
    subject_name = models.CharField(max_length=100)
    branch = models.CharField(max_length=50, choices=BRANCHES)
    semester = models.IntegerField()
    credits = models.IntegerField()
    theory_marks = models.IntegerField(default=100)
    practical_marks = models.IntegerField(default=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['semester', 'subject_code']
        indexes = [
            models.Index(fields=['subject_code']),
            models.Index(fields=['branch', 'semester']),
        ]
    
    def __str__(self):
        return f"{self.subject_code} - {self.subject_name}"


class Course(models.Model):
    SECTIONS = [
        ('A', 'Section A'),
        ('B', 'Section B'),
        ('C', 'Section C'),
    ]
    
    id = models.AutoField(primary_key=True)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='courses')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='courses')
    semester = models.IntegerField()
    section = models.CharField(max_length=10, choices=SECTIONS)
    academic_year = models.CharField(max_length=10)  # e.g., "2024-25"
    total_classes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['semester', 'section']
        unique_together = ['faculty', 'subject', 'semester', 'section', 'academic_year']
        indexes = [
            models.Index(fields=['faculty', 'academic_year']),
            models.Index(fields=['subject', 'academic_year']),
        ]
    
    def __str__(self):
        return f"{self.subject.subject_code} - {self.section} ({self.academic_year})"


class Enrollment(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('DROPPED', 'Dropped'),
        ('COMPLETED', 'Completed'),
    ]
    
    id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    semester = models.IntegerField()
    academic_year = models.CharField(max_length=10)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    enrolled_date = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-enrolled_date']
        unique_together = ['student', 'subject', 'semester', 'academic_year']
        indexes = [
            models.Index(fields=['student', 'academic_year']),
            models.Index(fields=['course', 'academic_year']),
        ]
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.subject.subject_code}"


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('PRESENT', 'Present'),
        ('ABSENT', 'Absent'),
        ('LEAVE', 'Leave'),
    ]
    
    id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='attendance_records')
    class_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    marked_by = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, related_name='marked_attendance')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-class_date']
        unique_together = ['student', 'course', 'class_date']
        indexes = [
            models.Index(fields=['student', 'course']),
            models.Index(fields=['class_date']),
        ]
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.course} - {self.class_date}"


class Marks(models.Model):
    GRADES = [
        ('A+', 'A+'),
        ('A', 'A'),
        ('B+', 'B+'),
        ('B', 'B'),
        ('C', 'C'),
        ('D', 'D'),
        ('F', 'F'),
    ]
    
    id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='marks')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='marks')
    theory_marks = models.IntegerField(null=True, blank=True)
    practical_marks = models.IntegerField(null=True, blank=True)
    total_marks = models.IntegerField(null=True, blank=True)
    grade = models.CharField(max_length=5, choices=GRADES, null=True, blank=True)
    semester = models.IntegerField()
    academic_year = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-academic_year']
        unique_together = ['student', 'subject', 'semester', 'academic_year']
        indexes = [
            models.Index(fields=['student', 'academic_year']),
            models.Index(fields=['subject', 'academic_year']),
        ]
    
    def save(self, *args, **kwargs):
        """Calculate total marks when saving"""
        if self.theory_marks is not None and self.practical_marks is not None:
            self.total_marks = self.theory_marks + self.practical_marks
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.subject.subject_code}"


# ============= Fee Management Models =============

class FeeStructure(models.Model):
    BRANCHES = [
        ('CSE', 'Computer Science'),
        ('ECE', 'Electronics & Communication'),
        ('ME', 'Mechanical'),
        ('CE', 'Civil'),
        ('EE', 'Electrical'),
    ]
    
    id = models.AutoField(primary_key=True)
    branch = models.CharField(max_length=50, choices=BRANCHES)
    semester = models.IntegerField()
    tuition_fee = models.DecimalField(max_digits=10, decimal_places=2)
    hostel_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    library_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    lab_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_fee = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['semester']
        unique_together = ['branch', 'semester']
        indexes = [
            models.Index(fields=['branch', 'semester']),
        ]
    
    def save(self, *args, **kwargs):
        """Calculate total fee when saving"""
        self.total_fee = (
            self.tuition_fee + 
            self.hostel_fee + 
            self.library_fee + 
            self.lab_fee
        )
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.branch} - Semester {self.semester}"


class FeePayment(models.Model):
    PAYMENT_STATUS = [
        ('PENDING', 'Pending'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
    ]
    
    id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='fee_payments')
    fee_structure = models.ForeignKey(FeeStructure, on_delete=models.CASCADE, related_name='payments')
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    transaction_id = models.CharField(max_length=100, unique=True)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='PENDING')
    receipt_number = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-payment_date']
        indexes = [
            models.Index(fields=['student', 'payment_status']),
            models.Index(fields=['transaction_id']),
        ]
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.amount_paid}"


# ============= Announcement Model =============

class Announcement(models.Model):
    TARGET_AUDIENCE = [
        ('STUDENT', 'Student'),
        ('FACULTY', 'Faculty'),
        ('ALL', 'All'),
    ]
    
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_by = models.ForeignKey(Admin, on_delete=models.SET_NULL, null=True, related_name='announcements')
    target_audience = models.CharField(max_length=50, choices=TARGET_AUDIENCE, default='ALL')
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['target_audience']),
        ]
    
    def __str__(self):
        return self.title


# ============= Password Reset Token Model =============

class PasswordResetToken(models.Model):
    TOKEN_TYPES = [
        ('STUDENT', 'Student'),
        ('FACULTY', 'Faculty'),
        ('ADMIN', 'Admin'),
    ]
    
    id = models.AutoField(primary_key=True)
    token = models.CharField(max_length=255, unique=True)
    user_id = models.IntegerField()  # Generic user ID
    token_type = models.CharField(max_length=20, choices=TOKEN_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['token']),
            models.Index(fields=['user_id', 'token_type']),
        ]
    
    def is_expired(self):
        return timezone.now() > self.expires_at
    
    def __str__(self):
        return f"{self.token_type} - {self.user_id}"

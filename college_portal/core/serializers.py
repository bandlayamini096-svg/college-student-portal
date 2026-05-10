from rest_framework import serializers
from core.models import (
    Student, Faculty, Admin, Subject, Course, Enrollment, 
    Attendance, Marks, FeeStructure, FeePayment, Announcement, PasswordResetToken
)
from django.core.validators import RegexValidator, EmailValidator
import re

# ============= Validators =============

class PasswordValidator:
    """Validate password strength"""
    @staticmethod
    def validate_password(password):
        if len(password) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters long")
        if not re.search(r'[A-Z]', password):
            raise serializers.ValidationError("Password must contain at least one uppercase letter")
        if not re.search(r'\d', password):
            raise serializers.ValidationError("Password must contain at least one digit")
        if not re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password):
            raise serializers.ValidationError("Password must contain at least one special character")
        return password

# ============= Authentication Serializers =============

class StudentRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'name', 'email', 'phone', 'password', 'password_confirm', 'branch', 'enrollment_year']
        extra_kwargs = {
            'email': {'validators': [EmailValidator()]},
        }
    
    def validate(self, data):
        if data['password'] != data.pop('password_confirm'):
            raise serializers.ValidationError({"password": "Passwords do not match"})
        
        PasswordValidator.validate_password(data['password'])
        
        if Student.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError({"email": "Email already registered"})
        
        return data
    
    def create(self, validated_data):
        password = validated_data.pop('password')
        student = Student(**validated_data)
        student.set_password(password)
        student.save()
        return student


class FacultyRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = Faculty
        fields = ['id', 'name', 'email', 'phone', 'password', 'password_confirm', 'department', 'designation']
        extra_kwargs = {
            'email': {'validators': [EmailValidator()]},
        }
    
    def validate(self, data):
        if data['password'] != data.pop('password_confirm'):
            raise serializers.ValidationError({"password": "Passwords do not match"})
        
        PasswordValidator.validate_password(data['password'])
        
        if Faculty.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError({"email": "Email already registered"})
        
        return data
    
    def create(self, validated_data):
        password = validated_data.pop('password')
        faculty = Faculty(**validated_data)
        faculty.set_password(password)
        faculty.save()
        return faculty


class AdminRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = Admin
        fields = ['id', 'name', 'email', 'phone', 'password', 'password_confirm', 'role']
        extra_kwargs = {
            'email': {'validators': [EmailValidator()]},
        }
    
    def validate(self, data):
        if data['password'] != data.pop('password_confirm'):
            raise serializers.ValidationError({"password": "Passwords do not match"})
        
        PasswordValidator.validate_password(data['password'])
        
        if Admin.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError({"email": "Email already registered"})
        
        return data
    
    def create(self, validated_data):
        password = validated_data.pop('password')
        admin = Admin(**validated_data)
        admin.set_password(password)
        admin.save()
        return admin


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


class JwtResponseSerializer(serializers.Serializer):
    token = serializers.CharField()
    type = serializers.CharField(default='Bearer')
    userId = serializers.IntegerField()
    email = serializers.EmailField()
    name = serializers.CharField()
    role = serializers.CharField()


class PasswordResetSerializer(serializers.Serializer):
    email = serializers.EmailField()


class PasswordResetConfirmSerializer(serializers.Serializer):
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True)
    new_password_confirm = serializers.CharField(write_only=True)
    
    def validate(self, data):
        if data['new_password'] != data.pop('new_password_confirm'):
            raise serializers.ValidationError({"new_password": "Passwords do not match"})
        
        PasswordValidator.validate_password(data['new_password'])
        return data


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    new_password_confirm = serializers.CharField(write_only=True)
    
    def validate(self, data):
        if data['new_password'] != data.pop('new_password_confirm'):
            raise serializers.ValidationError({"new_password": "Passwords do not match"})
        
        PasswordValidator.validate_password(data['new_password'])
        return data


# ============= Student Serializers =============

class StudentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'roll_number', 'name', 'email', 'phone', 'branch', 'semester', 
                  'enrollment_year', 'dob', 'address', 'city', 'pincode', 'created_at', 'updated_at']
        read_only_fields = ['id', 'roll_number', 'created_at', 'updated_at']


class StudentUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['phone', 'address', 'city', 'pincode', 'dob']


# ============= Faculty Serializers =============

class FacultyProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Faculty
        fields = ['id', 'name', 'email', 'phone', 'designation', 'department', 
                  'qualification', 'experience_years', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


# ============= Subject & Course Serializers =============

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['id', 'subject_code', 'subject_name', 'branch', 'semester', 
                  'credits', 'theory_marks', 'practical_marks', 'created_at']
        read_only_fields = ['id', 'created_at']


class CourseSerializer(serializers.ModelSerializer):
    faculty_name = serializers.CharField(source='faculty.name', read_only=True)
    subject_code = serializers.CharField(source='subject.subject_code', read_only=True)
    subject_name = serializers.CharField(source='subject.subject_name', read_only=True)
    
    class Meta:
        model = Course
        fields = ['id', 'faculty', 'faculty_name', 'subject', 'subject_code', 'subject_name', 
                  'semester', 'section', 'academic_year', 'total_classes', 'created_at']
        read_only_fields = ['id', 'created_at']


# ============= Enrollment Serializers =============

class EnrollmentSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.name', read_only=True)
    student_roll_number = serializers.CharField(source='student.roll_number', read_only=True)
    subject_code = serializers.CharField(source='subject.subject_code', read_only=True)
    subject_name = serializers.CharField(source='subject.subject_name', read_only=True)
    course_display = serializers.CharField(source='course.__str__', read_only=True)
    
    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'student_name', 'student_roll_number', 'subject', 'subject_code', 
                  'subject_name', 'course', 'course_display', 'semester', 'academic_year', 'status', 'enrolled_date']
        read_only_fields = ['id', 'enrolled_date']


# ============= Attendance Serializers =============

class AttendanceSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.name', read_only=True)
    student_roll_number = serializers.CharField(source='student.roll_number', read_only=True)
    course_display = serializers.CharField(source='course.__str__', read_only=True)
    faculty_name = serializers.CharField(source='marked_by.name', read_only=True)
    
    class Meta:
        model = Attendance
        fields = ['id', 'student', 'student_name', 'student_roll_number', 'course', 'course_display', 
                  'class_date', 'status', 'marked_by', 'faculty_name', 'created_at']
        read_only_fields = ['id', 'created_at']


# ============= Marks Serializers =============

class MarksSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.name', read_only=True)
    student_roll_number = serializers.CharField(source='student.roll_number', read_only=True)
    subject_code = serializers.CharField(source='subject.subject_code', read_only=True)
    subject_name = serializers.CharField(source='subject.subject_name', read_only=True)
    
    class Meta:
        model = Marks
        fields = ['id', 'student', 'student_name', 'student_roll_number', 'subject', 'subject_code', 
                  'subject_name', 'course', 'theory_marks', 'practical_marks', 'total_marks', 'grade', 
                  'semester', 'academic_year', 'created_at', 'updated_at']
        read_only_fields = ['id', 'total_marks', 'created_at', 'updated_at']


# ============= Fee Serializers =============

class FeeStructureSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeeStructure
        fields = ['id', 'branch', 'semester', 'tuition_fee', 'hostel_fee', 'library_fee', 
                  'lab_fee', 'total_fee', 'due_date', 'created_at']
        read_only_fields = ['id', 'total_fee', 'created_at']


class FeePaymentSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.name', read_only=True)
    student_roll_number = serializers.CharField(source='student.roll_number', read_only=True)
    
    class Meta:
        model = FeePayment
        fields = ['id', 'student', 'student_name', 'student_roll_number', 'fee_structure', 
                  'amount_paid', 'payment_date', 'transaction_id', 'payment_status', 
                  'receipt_number', 'created_at', 'updated_at']
        read_only_fields = ['id', 'payment_date', 'created_at', 'updated_at']


# ============= Announcement Serializers =============

class AnnouncementSerializer(serializers.ModelSerializer):
    admin_name = serializers.CharField(source='created_by.name', read_only=True)
    
    class Meta:
        model = Announcement
        fields = ['id', 'title', 'description', 'created_by', 'admin_name', 'target_audience', 
                  'created_at', 'expires_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

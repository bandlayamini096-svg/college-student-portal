from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth.hashers import make_password
from core.models import Student, Faculty, Admin, PasswordResetToken
from core.serializers import (
    StudentRegisterSerializer, FacultyRegisterSerializer, AdminRegisterSerializer,
    LoginSerializer, JwtResponseSerializer, PasswordResetSerializer, PasswordResetConfirmSerializer,
    ChangePasswordSerializer
)
from core.authentication import JWTUtils
from core.exceptions import (
    ForbiddenException, InvalidCredentialsException,
    UserAlreadyExistsException
)
from django.utils import timezone
from datetime import timedelta
import secrets
from django.core.mail import send_mail
from django.conf import settings


# ============= Student Authentication Views =============

@api_view(['POST'])
@permission_classes([AllowAny])
def student_register(request):
    """Register a new student"""
    serializer = StudentRegisterSerializer(data=request.data)
    
    if serializer.is_valid():
        student = serializer.save()
        
        # Generate roll number if not provided
        if not student.roll_number:
            student.roll_number = f"STU{student.id:05d}"
            student.save()
        
        return Response({
            'id': student.id,
            'name': student.name,
            'email': student.email,
            'roll_number': student.roll_number,
            'role': 'STUDENT',
            'message': 'Registration successful. Please login.'
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def student_login(request):
    """Student login endpoint"""
    serializer = LoginSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    
    try:
        student = Student.objects.get(email=email)
    except Student.DoesNotExist:
        raise InvalidCredentialsException('Invalid email or password')
    
    if not student.check_password(password):
        raise InvalidCredentialsException('Invalid email or password')
    
    if not student.is_active:
        raise ForbiddenException('Account is inactive')
    
    token = JWTUtils.generate_token(
        user_id=student.id,
        email=student.email,
        role='STUDENT',
        user_type='student'
    )
    
    response_data = {
        'token': token,
        'type': 'Bearer',
        'userId': student.id,
        'email': student.email,
        'name': student.name,
        'role': 'STUDENT'
    }
    
    return Response(response_data, status=status.HTTP_200_OK)


# ============= Faculty Authentication Views =============

@api_view(['POST'])
@permission_classes([AllowAny])
def faculty_register(request):
    """Register a new faculty"""
    serializer = FacultyRegisterSerializer(data=request.data)
    
    if serializer.is_valid():
        faculty = serializer.save()
        
        return Response({
            'id': faculty.id,
            'name': faculty.name,
            'email': faculty.email,
            'role': 'FACULTY',
            'message': 'Registration successful. Please login.'
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def faculty_login(request):
    """Faculty login endpoint"""
    serializer = LoginSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    
    try:
        faculty = Faculty.objects.get(email=email)
    except Faculty.DoesNotExist:
        raise InvalidCredentialsException('Invalid email or password')
    
    if not faculty.check_password(password):
        raise InvalidCredentialsException('Invalid email or password')
    
    if not faculty.is_active:
        raise ForbiddenException('Account is inactive')
    
    token = JWTUtils.generate_token(
        user_id=faculty.id,
        email=faculty.email,
        role='FACULTY',
        user_type='faculty'
    )
    
    response_data = {
        'token': token,
        'type': 'Bearer',
        'userId': faculty.id,
        'email': faculty.email,
        'name': faculty.name,
        'role': 'FACULTY'
    }
    
    return Response(response_data, status=status.HTTP_200_OK)


# ============= Admin Authentication Views =============

@api_view(['POST'])
@permission_classes([AllowAny])
def admin_register(request):
    """Register a new admin - SuperAdmin only"""
    if Admin.objects.exists():
        if not getattr(request.user, 'is_authenticated', False) or getattr(request.user, 'role', '') != 'SuperAdmin':
            raise ForbiddenException('Only SuperAdmin can register a new admin')

    serializer = AdminRegisterSerializer(data=request.data)
    
    if serializer.is_valid():
        admin = serializer.save()
        
        return Response({
            'id': admin.id,
            'name': admin.name,
            'email': admin.email,
            'role': admin.role,
            'message': 'Registration successful. Please login.'
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def admin_login(request):
    """Admin login endpoint"""
    serializer = LoginSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    
    try:
        admin = Admin.objects.get(email=email)
    except Admin.DoesNotExist:
        raise InvalidCredentialsException('Invalid email or password')
    
    if not admin.check_password(password):
        raise InvalidCredentialsException('Invalid email or password')
    
    if not admin.is_active:
        raise ForbiddenException('Account is inactive')
    
    token = JWTUtils.generate_token(
        user_id=admin.id,
        email=admin.email,
        role=admin.role,
        user_type='admin'
    )
    
    response_data = {
        'token': token,
        'type': 'Bearer',
        'userId': admin.id,
        'email': admin.email,
        'name': admin.name,
        'role': admin.role
    }
    
    return Response(response_data, status=status.HTTP_200_OK)


# ============= Password Management Views =============

@api_view(['POST'])
@permission_classes([AllowAny])
def forgot_password(request):
    """Send password reset link to email"""
    serializer = PasswordResetSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    email = serializer.validated_data['email']
    user_type = None
    user = None
    
    # Check which user type
    if Student.objects.filter(email=email).exists():
        user = Student.objects.get(email=email)
        user_type = 'STUDENT'
    elif Faculty.objects.filter(email=email).exists():
        user = Faculty.objects.get(email=email)
        user_type = 'FACULTY'
    elif Admin.objects.filter(email=email).exists():
        user = Admin.objects.get(email=email)
        user_type = 'ADMIN'
    else:
        # Don't reveal if email exists or not
        return Response(
            {'message': 'If email exists, reset link will be sent.'},
            status=status.HTTP_200_OK
        )
    
    # Generate reset token
    token = secrets.token_urlsafe(32)
    expires_at = timezone.now() + timedelta(hours=24)
    
    PasswordResetToken.objects.create(
        token=token,
        user_id=user.id,
        token_type=user_type,
        expires_at=expires_at
    )
    
    # Send email
    reset_link = f"http://localhost:3000/reset-password?token={token}"
    send_mail(
        'Password Reset Request',
        f'Click the link to reset your password: {reset_link}',
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=True,
    )
    
    return Response(
        {'message': 'Reset link sent to email'},
        status=status.HTTP_200_OK
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def reset_password(request):
    """Reset password using token"""
    serializer = PasswordResetConfirmSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    token = serializer.validated_data['token']
    new_password = serializer.validated_data['new_password']
    
    try:
        reset_token = PasswordResetToken.objects.get(token=token, is_used=False)
    except PasswordResetToken.DoesNotExist:
        return Response(
            {'error': 'Invalid or expired token'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    if reset_token.is_expired():
        return Response(
            {'error': 'Token has expired'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Update password based on user type
    if reset_token.token_type == 'STUDENT':
        user = Student.objects.get(id=reset_token.user_id)
    elif reset_token.token_type == 'FACULTY':
        user = Faculty.objects.get(id=reset_token.user_id)
    else:  # ADMIN
        user = Admin.objects.get(id=reset_token.user_id)
    
    user.set_password(new_password)
    user.save()
    
    reset_token.is_used = True
    reset_token.save()
    
    return Response(
        {'message': 'Password reset successfully'},
        status=status.HTTP_200_OK
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    """Change password for authenticated user"""
    serializer = ChangePasswordSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    old_password = serializer.validated_data['old_password']
    new_password = serializer.validated_data['new_password']
    
    # Determine user type and get user
    user_type = getattr(request.user, 'user_type', None)
    user_id = getattr(request.user, 'user_id', None)
    
    if not user_type or not user_id:
        return Response(
            {'error': 'Invalid token'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    if user_type == 'student':
        user = Student.objects.get(id=user_id)
    elif user_type == 'faculty':
        user = Faculty.objects.get(id=user_id)
    else:  # admin
        user = Admin.objects.get(id=user_id)
    
    if not user.check_password(old_password):
        return Response(
            {'error': 'Old password is incorrect'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user.set_password(new_password)
    user.save()
    
    return Response(
        {'message': 'Password changed successfully'},
        status=status.HTTP_200_OK
    )

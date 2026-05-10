from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from core.models import Admin, Student, Faculty, Subject, Course, Announcement, FeeStructure
from core.permissions import IsAdmin
from core.serializers import (
    StudentProfileSerializer, FacultyProfileSerializer, SubjectSerializer, 
    CourseSerializer, AnnouncementSerializer, FeeStructureSerializer
)


# ============= Admin Dashboard =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def admin_dashboard(request):
    """Get admin dashboard statistics"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    stats = {
        'total_students': Student.objects.filter(is_active=True).count(),
        'total_faculty': Faculty.objects.filter(is_active=True).count(),
        'total_courses': Course.objects.count(),
        'total_subjects': Subject.objects.count(),
        'recent_announcements': Announcement.objects.count(),
    }
    
    return Response(stats, status=status.HTTP_200_OK)


# ============= User Management =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def get_all_students(request):
    """Get all students with filters"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    branch = request.query_params.get('branch')
    semester = request.query_params.get('semester')
    is_active = request.query_params.get('is_active')
    
    students = Student.objects.all()
    
    if branch:
        students = students.filter(branch=branch)
    if semester:
        students = students.filter(semester=semester)
    if is_active:
        students = students.filter(is_active=is_active.lower() == 'true')
    
    serializer = StudentProfileSerializer(students, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def get_all_faculty(request):
    """Get all faculty members with filters"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    department = request.query_params.get('department')
    is_active = request.query_params.get('is_active')
    
    faculty = Faculty.objects.all()
    
    if department:
        faculty = faculty.filter(department=department)
    if is_active:
        faculty = faculty.filter(is_active=is_active.lower() == 'true')
    
    serializer = FacultyProfileSerializer(faculty, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsAdmin])
def deactivate_user(request):
    """Deactivate a student or faculty"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    user_id = request.data.get('user_id')
    user_type = request.data.get('user_type')  # 'student' or 'faculty'
    
    if user_type == 'student':
        try:
            student = Student.objects.get(id=user_id)
            student.is_active = False
            student.save()
            return Response(
                {'message': f'Student {student.name} deactivated'},
                status=status.HTTP_200_OK
            )
        except Student.DoesNotExist:
            return Response(
                {'error': 'Student not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    elif user_type == 'faculty':
        try:
            faculty = Faculty.objects.get(id=user_id)
            faculty.is_active = False
            faculty.save()
            return Response(
                {'message': f'Faculty {faculty.name} deactivated'},
                status=status.HTTP_200_OK
            )
        except Faculty.DoesNotExist:
            return Response(
                {'error': 'Faculty not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    return Response(
        {'error': 'Invalid user type'},
        status=status.HTTP_400_BAD_REQUEST
    )


# ============= Subject Management =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def get_all_subjects(request):
    """Get all subjects with filters"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    branch = request.query_params.get('branch')
    semester = request.query_params.get('semester')
    
    subjects = Subject.objects.all()
    
    if branch:
        subjects = subjects.filter(branch=branch)
    if semester:
        subjects = subjects.filter(semester=semester)
    
    serializer = SubjectSerializer(subjects, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsAdmin])
def create_subject(request):
    """Create a new subject"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    serializer = SubjectSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ============= Course Management =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def get_all_courses(request):
    """Get all courses with filters"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    academic_year = request.query_params.get('academic_year')
    semester = request.query_params.get('semester')
    
    courses = Course.objects.all()
    
    if academic_year:
        courses = courses.filter(academic_year=academic_year)
    if semester:
        courses = courses.filter(semester=semester)
    
    serializer = CourseSerializer(courses, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsAdmin])
def create_course(request):
    """Create a new course"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    serializer = CourseSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ============= Announcement Management =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def get_announcements(request):
    """Get announcements"""
    announcements = Announcement.objects.all().order_by('-created_at')
    
    target_audience = request.query_params.get('target_audience')
    if target_audience:
        announcements = announcements.filter(target_audience=target_audience)
    
    serializer = AnnouncementSerializer(announcements, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsAdmin])
def create_announcement(request):
    """Create a new announcement"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    data = request.data.copy()
    data['created_by'] = admin.id
    
    serializer = AnnouncementSerializer(data=data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ============= Fee Structure Management =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def get_fee_structures(request):
    """Get all fee structures"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    branch = request.query_params.get('branch')
    
    fee_structures = FeeStructure.objects.all()
    
    if branch:
        fee_structures = fee_structures.filter(branch=branch)
    
    serializer = FeeStructureSerializer(fee_structures, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsAdmin])
def create_fee_structure(request):
    """Create a new fee structure"""
    try:
        admin = Admin.objects.get(id=request.user.user_id)
    except Admin.DoesNotExist:
        return Response(
            {'error': 'Admin not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    serializer = FeeStructureSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from core.models import Faculty, Course, Attendance, Student, Enrollment
from core.permissions import IsFaculty
from core.serializers import (
    FacultyProfileSerializer, CourseSerializer, AttendanceSerializer,
    StudentProfileSerializer
)


# ============= Faculty Profile Views =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsFaculty])
def get_faculty_profile(request):
    """Get current faculty profile"""
    try:
        faculty = Faculty.objects.get(id=request.user.user_id)
        serializer = FacultyProfileSerializer(faculty)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Faculty.DoesNotExist:
        return Response(
            {'error': 'Faculty not found'},
            status=status.HTTP_404_NOT_FOUND
        )


# ============= Faculty Courses Views =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsFaculty])
def get_faculty_courses(request):
    """Get all courses assigned to faculty"""
    try:
        faculty = Faculty.objects.get(id=request.user.user_id)
    except Faculty.DoesNotExist:
        return Response(
            {'error': 'Faculty not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    academic_year = request.query_params.get('academic_year')
    
    courses = Course.objects.filter(faculty=faculty)
    
    if academic_year:
        courses = courses.filter(academic_year=academic_year)
    
    serializer = CourseSerializer(courses, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsFaculty])
def get_students_by_faculty(request):
    """Get students enrolled in all courses for current faculty"""
    try:
        faculty = Faculty.objects.get(id=request.user.user_id)
    except Faculty.DoesNotExist:
        return Response(
            {'error': 'Faculty not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    course_id = request.query_params.get('course_id')
    courses = Course.objects.filter(faculty=faculty)

    if course_id:
        courses = courses.filter(id=course_id)

    student_ids = Enrollment.objects.filter(course__in=courses).values_list('student_id', flat=True).distinct()
    students = Student.objects.filter(id__in=student_ids)

    serializer = StudentProfileSerializer(students, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# ============= Attendance Management =============

@api_view(['POST'])
@permission_classes([IsAuthenticated, IsFaculty])
def mark_attendance(request):
    """Mark attendance for a course"""
    try:
        faculty = Faculty.objects.get(id=request.user.user_id)
    except Faculty.DoesNotExist:
        return Response(
            {'error': 'Faculty not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    course_id = request.data.get('course_id')
    class_date = request.data.get('class_date')
    attendance_data = request.data.get('attendance', [])
    
    try:
        course = Course.objects.get(id=course_id, faculty=faculty)
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    created_records = []
    
    for record in attendance_data:
        student_id = record.get('student_id')
        status_value = record.get('status')
        
        try:
            student = Student.objects.get(id=student_id)
        except Student.DoesNotExist:
            continue
        
        # Update or create attendance
        attendance, created = Attendance.objects.update_or_create(
            student=student,
            course=course,
            class_date=class_date,
            defaults={
                'status': status_value,
                'marked_by': faculty
            }
        )
        
        created_records.append(AttendanceSerializer(attendance).data)
    
    return Response({
        'message': f'Attendance marked for {len(created_records)} students',
        'records': created_records
    }, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsFaculty])
def get_course_attendance(request):
    """Get attendance records for a specific course"""
    try:
        faculty = Faculty.objects.get(id=request.user.user_id)
    except Faculty.DoesNotExist:
        return Response(
            {'error': 'Faculty not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    course_id = request.query_params.get('course_id')
    
    try:
        course = Course.objects.get(id=course_id, faculty=faculty)
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    attendance_records = Attendance.objects.filter(course=course).order_by('-class_date')
    
    serializer = AttendanceSerializer(attendance_records, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsFaculty])
def get_student_course_attendance(request):
    """Get attendance for a specific student in a course"""
    try:
        faculty = Faculty.objects.get(id=request.user.user_id)
    except Faculty.DoesNotExist:
        return Response(
            {'error': 'Faculty not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    course_id = request.query_params.get('course_id')
    student_id = request.query_params.get('student_id')
    
    try:
        course = Course.objects.get(id=course_id, faculty=faculty)
        student = Student.objects.get(id=student_id)
    except (Course.DoesNotExist, Student.DoesNotExist):
        return Response(
            {'error': 'Course or Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    attendance_records = Attendance.objects.filter(
        student=student,
        course=course
    ).order_by('-class_date')
    
    total = attendance_records.count()
    present = attendance_records.filter(status='PRESENT').count()
    percentage = (present / total * 100) if total > 0 else 0
    
    serializer = AttendanceSerializer(attendance_records, many=True)
    
    return Response({
        'attendance_records': serializer.data,
        'total_classes': total,
        'present': present,
        'percentage': round(percentage, 2)
    }, status=status.HTTP_200_OK)

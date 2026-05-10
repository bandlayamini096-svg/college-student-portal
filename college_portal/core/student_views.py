from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from core.models import (
    Student, Enrollment, Attendance, Marks, FeePayment, FeeStructure
)
from core.permissions import IsStudent
from core.serializers import (
    StudentProfileSerializer, StudentUpdateSerializer, EnrollmentSerializer,
    AttendanceSerializer, MarksSerializer, FeePaymentSerializer
)


# ============= Student Profile Views =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsStudent])
def get_student_profile(request):
    """Get current student profile"""
    try:
        student = Student.objects.get(id=request.user.user_id)
        serializer = StudentProfileSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['PUT'])
@permission_classes([IsAuthenticated, IsStudent])
def update_student_profile(request):
    """Update student profile"""
    try:
        student = Student.objects.get(id=request.user.user_id)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    serializer = StudentUpdateSerializer(student, data=request.data, partial=True)
    
    if serializer.is_valid():
        serializer.save()
        return Response(
            {'message': 'Profile updated successfully', 'data': serializer.data},
            status=status.HTTP_200_OK
        )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ============= Enrollment Views =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsStudent])
def get_student_enrollments(request):
    """Get all enrollments for current student"""
    try:
        student = Student.objects.get(id=request.user.user_id)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    academic_year = request.query_params.get('academic_year')
    semester = request.query_params.get('semester')
    
    enrollments = Enrollment.objects.filter(student=student)
    
    if academic_year:
        enrollments = enrollments.filter(academic_year=academic_year)
    if semester:
        enrollments = enrollments.filter(semester=semester)
    
    serializer = EnrollmentSerializer(enrollments, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsStudent])
def enroll_in_course(request):
    """Enroll student in a course"""
    try:
        student = Student.objects.get(id=request.user.user_id)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Check if already enrolled
    subject_id = request.data.get('subject_id')
    academic_year = request.data.get('academic_year')
    semester = request.data.get('semester')
    course_id = request.data.get('course_id')
    
    if Enrollment.objects.filter(
        student=student,
        subject_id=subject_id,
        academic_year=academic_year
    ).exists():
        return Response(
            {'error': 'Already enrolled in this course'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    enrollment = Enrollment.objects.create(
        student=student,
        subject_id=subject_id,
        course_id=course_id,
        semester=semester,
        academic_year=academic_year
    )
    
    serializer = EnrollmentSerializer(enrollment)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


# ============= Attendance Views =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsStudent])
def get_student_attendance(request):
    """Get attendance records for current student"""
    try:
        student = Student.objects.get(id=request.user.user_id)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    course_id = request.query_params.get('course_id')
    
    attendance_records = Attendance.objects.filter(student=student)
    
    if course_id:
        attendance_records = attendance_records.filter(course_id=course_id)
    
    serializer = AttendanceSerializer(attendance_records, many=True)
    
    # Calculate attendance percentage
    total = attendance_records.count()
    present = attendance_records.filter(status='PRESENT').count()
    percentage = (present / total * 100) if total > 0 else 0
    
    return Response({
        'attendance_records': serializer.data,
        'total_classes': total,
        'present': present,
        'percentage': round(percentage, 2)
    }, status=status.HTTP_200_OK)


# ============= Marks Views =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsStudent])
def get_student_marks(request):
    """Get marks for current student"""
    try:
        student = Student.objects.get(id=request.user.user_id)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    semester = request.query_params.get('semester')
    academic_year = request.query_params.get('academic_year')
    
    marks = Marks.objects.filter(student=student)
    
    if semester:
        marks = marks.filter(semester=semester)
    if academic_year:
        marks = marks.filter(academic_year=academic_year)
    
    serializer = MarksSerializer(marks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# ============= Fee Management Views =============

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsStudent])
def get_student_fees(request):
    """Get fee structure and payment status for student"""
    try:
        student = Student.objects.get(id=request.user.user_id)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    try:
        fee_structure = FeeStructure.objects.get(
            branch=student.branch,
            semester=student.semester
        )
    except FeeStructure.DoesNotExist:
        return Response(
            {'error': 'Fee structure not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Get payments
    payments = FeePayment.objects.filter(student=student, fee_structure=fee_structure)
    paid_amount = sum(p.amount_paid for p in payments if p.payment_status == 'COMPLETED')
    
    return Response({
        'fee_structure': {
            'id': fee_structure.id,
            'total_fee': float(fee_structure.total_fee),
            'tuition_fee': float(fee_structure.tuition_fee),
            'hostel_fee': float(fee_structure.hostel_fee),
            'library_fee': float(fee_structure.library_fee),
            'lab_fee': float(fee_structure.lab_fee),
            'due_date': fee_structure.due_date,
        },
        'payments': FeePaymentSerializer(payments, many=True).data,
        'amount_paid': float(paid_amount),
        'balance': float(fee_structure.total_fee - paid_amount),
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsStudent])
def make_fee_payment(request):
    """Process fee payment for student"""
    try:
        student = Student.objects.get(id=request.user.user_id)
    except Student.DoesNotExist:
        return Response(
            {'error': 'Student not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    fee_structure_id = request.data.get('fee_structure_id')
    amount_paid = request.data.get('amount_paid')
    transaction_id = request.data.get('transaction_id')
    
    try:
        fee_structure = FeeStructure.objects.get(id=fee_structure_id)
    except FeeStructure.DoesNotExist:
        return Response(
            {'error': 'Fee structure not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Create receipt number
    import secrets
    receipt_number = f"REC-{student.id}-{secrets.token_hex(4).upper()}"
    
    payment = FeePayment.objects.create(
        student=student,
        fee_structure=fee_structure,
        amount_paid=amount_paid,
        transaction_id=transaction_id,
        payment_status='COMPLETED',
        receipt_number=receipt_number
    )
    
    serializer = FeePaymentSerializer(payment)
    return Response({
        'message': 'Payment processed successfully',
        'data': serializer.data
    }, status=status.HTTP_201_CREATED)

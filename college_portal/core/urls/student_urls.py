from django.urls import path
from core import student_views as views

urlpatterns = [
    # Profile
    path('profile', views.get_student_profile, name='student_profile'),
    path('profile/update', views.update_student_profile, name='update_profile'),
    
    # Enrollments
    path('enrollments', views.get_student_enrollments, name='student_enrollments'),
    path('enroll', views.enroll_in_course, name='enroll_course'),
    
    # Attendance
    path('attendance', views.get_student_attendance, name='student_attendance'),
    
    # Marks
    path('marks', views.get_student_marks, name='student_marks'),
    
    # Fees
    path('fees', views.get_student_fees, name='student_fees'),
    path('fees/pay', views.make_fee_payment, name='pay_fee'),
]

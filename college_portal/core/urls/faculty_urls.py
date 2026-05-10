from django.urls import path
from core import faculty_views as views

urlpatterns = [
    # Profile
    path('profile', views.get_faculty_profile, name='faculty_profile'),
    
    # Courses
    path('courses', views.get_faculty_courses, name='faculty_courses'),
    path('students', views.get_students_by_faculty, name='faculty_students'),
    
    # Attendance
    path('attendance/mark', views.mark_attendance, name='mark_attendance'),
    path('attendance/course', views.get_course_attendance, name='course_attendance'),
    path('attendance/student', views.get_student_course_attendance, name='student_course_attendance'),
]

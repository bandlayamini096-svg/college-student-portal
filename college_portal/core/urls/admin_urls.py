from django.urls import path
from core import admin_views as views

urlpatterns = [
    # Dashboard
    path('dashboard', views.admin_dashboard, name='admin_dashboard'),
    
    # User Management
    path('students', views.get_all_students, name='all_students'),
    path('faculty', views.get_all_faculty, name='all_faculty'),
    path('user/deactivate', views.deactivate_user, name='deactivate_user'),
    
    # Subjects
    path('subjects', views.get_all_subjects, name='all_subjects'),
    path('subjects/create', views.create_subject, name='create_subject'),
    
    # Courses
    path('courses', views.get_all_courses, name='all_courses'),
    path('courses/create', views.create_course, name='create_course'),
    
    # Announcements
    path('announcements', views.get_announcements, name='announcements'),
    path('announcements/create', views.create_announcement, name='create_announcement'),
    
    # Fee Structures
    path('fee-structures', views.get_fee_structures, name='fee_structures'),
    path('fee-structures/create', views.create_fee_structure, name='create_fee_structure'),
]

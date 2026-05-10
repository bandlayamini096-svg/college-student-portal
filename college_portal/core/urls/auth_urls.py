from django.urls import path
from core import views

urlpatterns = [
    # Student Auth
    path('student/register', views.student_register, name='student_register'),
    path('student/login', views.student_login, name='student_login'),
    
    # Faculty Auth
    path('faculty/register', views.faculty_register, name='faculty_register'),
    path('faculty/login', views.faculty_login, name='faculty_login'),
    
    # Admin Auth
    path('admin/register', views.admin_register, name='admin_register'),
    path('admin/login', views.admin_login, name='admin_login'),
    
    # Password Management
    path('forgot-password', views.forgot_password, name='forgot_password'),
    path('reset-password', views.reset_password, name='reset_password'),
    path('change-password', views.change_password, name='change_password'),
]

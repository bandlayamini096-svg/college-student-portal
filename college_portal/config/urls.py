"""
URL Configuration for college_portal project.
"""
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('core.urls.auth_urls')),
    path('api/student/', include('core.urls.student_urls')),
    path('api/faculty/', include('core.urls.faculty_urls')),
    path('api/admin/', include('core.urls.admin_urls')),
    
    # Swagger/OpenAPI
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema')),
]

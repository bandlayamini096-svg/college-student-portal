from rest_framework.permissions import BasePermission


class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and getattr(request.user, 'role', '').upper() == 'STUDENT')


class IsFaculty(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and getattr(request.user, 'role', '').upper() == 'FACULTY')


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and getattr(request.user, 'role', '').upper() in ['SUPERADMIN', 'ADMIN', 'ACCOUNTANT'])


class IsSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and getattr(request.user, 'role', '').upper() == 'SUPERADMIN')

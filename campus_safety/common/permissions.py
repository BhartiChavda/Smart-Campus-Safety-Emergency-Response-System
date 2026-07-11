from rest_framework import permissions

class IsAdminUser(permissions.BasePermission):
    """
    Allows access only to Admin users.
    """
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            (request.user.role == 'admin' or request.user.is_superuser)
        )

class IsStudentUser(permissions.BasePermission):
    """
    Allows access only to Students.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'student'

class IsSecurityStaffUser(permissions.BasePermission):
    """
    Allows access only to Security Staff.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'security'

class IsAdminOrSecurityStaffUser(permissions.BasePermission):
    """
    Allows access to either Admins or Security Staff.
    """
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            (request.user.role in ['admin', 'security'] or request.user.is_superuser)
        )

class IsOwnerOrAdminOrSecurity(permissions.BasePermission):
    """
    Permission check: only owner of object, admin, or security can view/edit it.
    """
    def has_object_permission(self, request, view, obj):
        # Admin or security can do anything
        if request.user.is_superuser or request.user.role in ['admin', 'security']:
            return True
        # Students can only access their own objects
        student_field = getattr(obj, 'student', None)
        if student_field:
            return student_field == request.user
        
        user_field = getattr(obj, 'user', None)
        if user_field:
            return user_field == request.user
            
        return False

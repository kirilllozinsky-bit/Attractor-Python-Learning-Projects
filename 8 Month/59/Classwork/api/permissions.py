from tkinter.font import names

from django.template.context_processors import request
from rest_framework import permissions

class IsUsernameLengthGreaterThan5(permissions.BasePermission):
    message = 'yout username is too short'

    def has_permission(self, request, view):
        return request.user and len(request.user.username)

class IsApStudent(permissions.BasePermission):
    message = 'Access only granted for ap-18 students'

    def has_permission(self, request, view):
        return request.user.groups.filter(name='ap-18').exists()

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        pass

    def has_permission(self, request, view):
        pass
from django.shortcuts import render
from rest_framework import generics, views, permissions
from rest_framework.decorators import permission_classes
from rest_framework.response import Response

from accounts.serializers import UserSerializer


class RegistrationView(generics.CreateAPIView):
    serializer_class = UserSerializer

class LogoutView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        request.user.auth_token.delete()
        return Response()
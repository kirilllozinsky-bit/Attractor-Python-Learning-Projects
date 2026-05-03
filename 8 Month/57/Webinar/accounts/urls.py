
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from accounts.views import RegistrationView, LogoutView

urlpatterns = [
    path('login/', obtain_auth_token),
    path('logout/', LogoutView.as_view()),

    path('register/', RegistrationView.as_view())
]

from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import (
    RegisterView,
    UserLoginView,
    ProfileUpdateView,
)

app_name = "accounts"

urlpatterns = [
    path(
        "register/",
        RegisterView.as_view(),
        name="register",
    ),

    path(
        "logout/",
        LogoutView.as_view(next_page="accounts:login",),
        name="logout",
    ),

    path(
        "login/",
        UserLoginView.as_view(),
        name="login",
    ),

    path(
        "profile/",
        ProfileUpdateView.as_view(),
        name="profile"
    )
]
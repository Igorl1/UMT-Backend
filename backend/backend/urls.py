"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from django.urls.conf import include
from accounts import views as accounts_views
from accounts.api import ChangePasswordView, LoginAPIView, DeleteAccountView
from django.contrib.auth.views import LoginView, LogoutView
from django.urls.base import reverse_lazy
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions


schema_view = get_schema_view(
    openapi.Info(
        title="UMT API",
        default_version="v1",
        description="API documentation for UMT Backend",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", accounts_views.HomeView, name="home"),
    path("accounts/home/", accounts_views.HomeView, name="home_page"),
    path("tracker/", include("tracker.urls")),
    path("api/password_reset/", include("django_rest_passwordreset.urls")),
    path("registration/", accounts_views.RegistrationView, name="registration"),
    path("registration/sign_up/", accounts_views.RegistrationView, name="sign_up_page"),
    path("registration/login/", accounts_views.LoginPageView, name="login_page"),
    path("registration/logout/", accounts_views.LogoutConfirmView, name="logout_page"),
    path(
        "registration/forgot_password/",
        accounts_views.ForgotPasswordView,
        name="forgot_password_page",
    ),
    path(
        "registration/reset_password/",
        accounts_views.ResetPasswordView,
        name="reset_password_page",
    ),
    path(
        "accounts/change_password/",
        accounts_views.ChangePasswordView,
        name="change_password_page",
    ),
    path("api/login/", LoginAPIView.as_view(), name="api_login"),
    path(
        "api/change_password/", ChangePasswordView.as_view(), name="change_password_api"
    ),
    path("api/delete_account/", DeleteAccountView.as_view(), name="delete_account_api"),
    path("logout/", accounts_views.LogoutConfirmView, name="logout"),
    path("delete_account/", accounts_views.DeleteAccountView, name="delete_account"),
    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    path(
        "redoc/",
        schema_view.with_ui("redoc", cache_timeout=0),
        name="schema-redoc",
    ),
]

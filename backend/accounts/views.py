from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
import requests
from django.shortcuts import redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout
from django.views.decorators.csrf import csrf_exempt
from accounts.forms import CustomUserCreationForm


@csrf_exempt
def RegistrationView(request):
    """
    Handle user registration.
    """
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('{"success": true}', content_type="application/json")
        else:
            import json

            return HttpResponse(
                json.dumps({"error": form.errors}),
                content_type="application/json",
                status=400,
            )
    else:
        form = CustomUserCreationForm()
    context = {"form": form}
    return render_frontend_template("registration/sign_up.html", context)


def LoginPageView(request):
    """
    Serve the login page HTML.
    """
    return render_frontend_template("registration/login.html", {})


def HomeView(request):
    """
    Home page view that handles both authenticated and anonymous users.

    - If user is logged in: redirect to their media tracker
    - If user is anonymous: show landing page
    """
    if request.user.is_authenticated:
        # User is logged in, redirect to their tracker
        return redirect("/tracker/")
    else:
        # User is not logged in, show home page
        return render_frontend_template("accounts/home.html", {})


@csrf_exempt
def LogoutConfirmView(request):
    """
    Show logout confirmation page and handle logout POST request.
    """
    if request.method == "POST":
        # User confirmed logout
        logout(request)
        return redirect("home")
    else:
        # Show logout confirmation page
        return render_frontend_template("registration/logout.html", {})


def DeleteAccountView(request):
    """
    Show account deletion confirmation page and handle account deletion POST request.
    Prevents deletion of admin accounts for security.
    """
    user = request.user

    if user.is_superuser:
        context = {
            "error_message": "Administrator accounts cannot be deleted.",
            "user": user,
        }
        return render_frontend_template("registration/delete_acc.html", context)

    if request.method == "POST":
        # User confirmed
        if user.is_superuser:
            return redirect("home")

        # Regular account
        logout(request)  # Log out
        user.delete()  # Then delete
        return redirect("home")
    else:
        # Show account deletion confirmation page
        context = {"user": user}
        return render_frontend_template("registration/delete_acc.html", context)


@csrf_exempt
def ChangePasswordView(request):
    """
    Serve the change password page HTML.
    """
    return render_frontend_template("accounts/change_password.html", {})


def ForgotPasswordView(request):
    """
    Serve the forgot password page HTML.
    """
    return render_frontend_template("registration/forgot_password.html", {})


def ResetPasswordView(request):
    """
    Serve the reset password page HTML.
    """
    return render_frontend_template("registration/reset_password.html", {})


def render_frontend_template(relative_path: str, context: dict):
    base = settings.FRONTEND_BASE_URL.rstrip("/")
    url = f"{base}/{relative_path}"
    try:
        resp = requests.get(url, timeout=settings.FRONTEND_TIMEOUT_SECONDS)
        resp.raise_for_status()
    except requests.RequestException:
        return HttpResponse("Frontend unavailable", status=502)

    html = resp.text
    return HttpResponse(html)

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import StudentRegistrationForm

# Registration View
def student_register(request):
    # If the user is already logged in, redirect to the dashboard
    if request.user.is_authenticated:
        return redirect('student_dashboard')

    # If it's a POST request, process the registration form
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect('student_login')  # Redirect to the login page after successful registration
    else:
        form = StudentRegistrationForm()

    return render(request, 'students/register.html', {'form': form})


# Login View
def student_login(request):
    # If the user is already logged in, redirect to the dashboard
    if request.user.is_authenticated:
        return redirect('student_dashboard')

    # If it's a POST request, process the login form
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            # Authenticate the user and log them in
            user = form.get_user()
            login(request, user)
            return redirect('student_dashboard')  # Redirect to the dashboard after successful login
    else:
        form = AuthenticationForm()

    return render(request, 'students/login.html', {'form': form})


# Dashboard View (Only accessible for logged-in users)
@login_required
def student_dashboard(request):
    return render(request, 'students/dashboard.html')


# Logout View
def student_logout(request):
    logout(request)  # Log the user out
    return redirect('student_login')  # Redirect to the login page after logout
from django.shortcuts import render, redirect
from .forms import TeacherRegistrationForm
from django.contrib.auth import login, authenticate

def teacher_register(request):
    if request.method == 'POST':
        form = TeacherRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('teacher_dashboard')
    else:
        form = TeacherRegistrationForm()
    return render(request, 'teachers/register.html', {'form': form})

def teacher_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('teacher_dashboard')
    return render(request, 'teachers/login.html')

def teacher_dashboard(request):
    return render(request, 'teachers/dashboard.html')
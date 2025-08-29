from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.hashers import check_password

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user_exists = User.objects.filter(username=username).exists()

        if not user_exists:
            messages.error(request, "Username is wrong 😞")
            return redirect('login')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('busdashboard')  # Change as per your next page
        else:
            messages.error(request, "Password is incorrect 🔐")
            return redirect('login')

    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Registered successfully! Please log in.")
        return redirect('login') 

    return render(request, 'register.html')

@login_required
def dashboard_view(request):
    return render(request, 'busdashboard.html')

def index_view(request):
    return render(request, 'index.html')

def search_bus_view(request):
    return render(request, 'searchbus.html')

def reset_view(request):
    return render(request, 'reset.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def newpass_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if not (username and old_password and new_password and confirm_password):
            messages.error(request, "Please fill in all the fields.")
            return redirect('newpass')

        if new_password != confirm_password:
            messages.error(request, "New Password and Confirm Password do not match!")
            return redirect('newpass')

        try:
            user = User.objects.get(username=username)
            if not check_password(old_password, user.password):
                messages.error(request, "Old password is incorrect.")
                return redirect('newpass')

            user.set_password(new_password)
            user.save()
            messages.success(request, "Password reset successful. Please login.")
            return redirect('login')
        except User.DoesNotExist:
            messages.error(request, "User does not exist.")
            return redirect('newpass')

    return render(request, 'newpass.html')
# views.py
from django.shortcuts import render

def bus_dashboard(request):
    return render(request, 'busdashboard.html')

def search_bus(request):
    return render(request, 'searchbus.html')

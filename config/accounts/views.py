from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# Create your views here.

def logout_page(request):
  logout(request)
  return redirect('main')

def login_page(request):
  if request.method == "POST":
    if "login" in request.POST:
      username = request.POST.get("username")
      password = request.POST.get("password")
      user = authenticate(
          request, username=username, password=password
      )
      if user is not None:
        login(request, user)
        return redirect("main")
    elif "signup" in request.POST:
      username = request.POST.get("username")
      password = request.POST.get("password")
      confirm_password = request.POST.get("confirm_password")
      if password != confirm_password:
        return render(
            request,
            "login.html",
            {"error": "Password and Confirm Password does not match"},
        )
      if User.objects.filter(username=username).exists():
        return render(
          request,
          "login.html",
          {"error": "Username already exists"},
        )
      User.objects.create_user(username=username, password=password)
  return render(request, "login.html")

@login_required
def profile(request):
  return render(request, "profile.html")
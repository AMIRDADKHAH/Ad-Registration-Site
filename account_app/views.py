from django.shortcuts import render, redirect
from django.views.generic import View
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login, logout
from account_app.models import User
from django.contrib import messages
from .forms import RegisterForm, LoginForm



class RegisterUserView(View):
    def get(self, request, *args, **kwargs):
            if request.user.is_authenticated:
                return redirect("home_app:home")
            form = RegisterForm()
            return render(request, "account_app/register.html", context={"form": form})

    def post(self, request):
        if request.user.is_authenticated:
            return redirect("home_app:home")
        form = RegisterForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            phone = cd.get("phone")
            email = cd.get("email")
            password = cd.get("password1")
            u = User.objects.create(phone=phone, email=email, password=make_password(password))
            u.save()
            user = authenticate(request, phone=phone, password=password)
            login(request, user)
            messages.success(request, "حساب کاربری شما با موفقیت ساخته شد")
            return redirect("home_app:home")

        return render(request, "account_app/register.html", context={"form": form})



class LoginUserView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect("home_app:home")
        form = LoginForm()
        return render(request, "account_app/login.html", context={"form": form})
    

    def post(self, request):
        if request.user.is_authenticated:
            return redirect("home_app:home")
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, username=cd.get('username'), password=cd.get('password'))
            login(request, user)
            messages.success(request, "با موفقیت وارد شدید")
            return redirect("home_app:home")

        return render(request, "account_app/login.html", context={"form": form})



def logoutview(request):
    logout(request)
    return redirect("home_app:home")
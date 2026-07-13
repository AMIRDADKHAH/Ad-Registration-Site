from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View, ListView, UpdateView, DeleteView
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login, logout
from account_app.models import User
from ad_app.models import Ad, Type
from django.contrib import messages
from .forms import RegisterForm, LoginForm, UserEditForm
from account_app.mixins import CustomLoginRequiredMixin, OwnerRequiredMixin
from ad_app.forms import AdForm
from django.urls import reverse_lazy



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



class MyAdsView(CustomLoginRequiredMixin, ListView):
    model = Ad
    template_name = "account_app/my_ads.html"

    def get_queryset(self):
        user_id = self.request.user.id
        return Ad.objects.filter(user=user_id).order_by('-updated')



class AdUpdateView(OwnerRequiredMixin, UpdateView):
    model = Ad
    form_class = AdForm
    template_name = "ad_app/ad_form.html"
    pk_url_kwarg = "id"
    success_url = reverse_lazy("account_app:my_ads")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()

        type_obj = get_object_or_404(
            Type,
            category=self.object.category
        )

        kwargs["list_fields"] = type_obj.field_list.copy()

        return kwargs
    
    
    def form_valid(self, form):
        messages.success(self.request, "آگهی با موفقیت ویرایش شد")

        return super().form_valid(form)
    

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["text"] = "ویرایش آگهی"

        return context
    


class AdDeleteView(OwnerRequiredMixin, DeleteView):
    model = Ad
    pk_url_kwarg = "id"
    success_url = reverse_lazy("account_app:my_ads")

    def get_success_url(self):
        messages.success(self.request, "آگهی با موفقیت حذف شد")
        return super().get_success_url()



class UserEditView(CustomLoginRequiredMixin, UpdateView):
    form_class = UserEditForm
    model = User
    template_name = "account_app/user_edit.html"
    success_url = reverse_lazy("home_app:home")

    def get_success_url(self):
        messages.success(self.request, "پروفایل شما با موفقیت ویرایش شد")
        return super().get_success_url()
    
    def get_object(self):
        return self.request.user
from django import forms
from . import models
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError
from account_app.models import User
from django.contrib.auth import authenticate



class UserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label="گذرواژه", widget=forms.PasswordInput)
    password2 = forms.CharField(label="تکرار گذرواژه", widget=forms.PasswordInput)

    class Meta:
        model = models.User
        fields = ('email', 'phone')

    
    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            raise ValidationError("گذرواژه ها شبیه هم نمی باشند", code="password_mismatch")

        return cleaned_data
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user



class UserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField()

    class Meta:
        model = models.User
        fields = ("email", "phone", "password", "is_active", "is_admin")




class RegisterForm(forms.Form):
    phone = forms.CharField(max_length=11, label="شماره تلفن", widget=forms.TextInput(attrs={
        "class": "input-style"
    }))
    email = forms.EmailField(max_length=150, required=False, label="ایمیل (اختیاری)", widget=forms.EmailInput(attrs={
        "class": "input-style"
    }))
    password1 = forms.CharField(label="رمز عبور", widget=forms.PasswordInput(attrs={
        "class": "input-style"
    }))
    password2 = forms.CharField(label="تکرار رمز عبور", widget=forms.PasswordInput(attrs={
        "class": "input-style"
    }))

    def clean(self):
        cd = super().clean()
        phone = cd.get("phone")
        email = cd.get("email")
        password1 = cd.get("password1")
        password2 = cd.get("password2")


        if not phone or phone[0:2] != "09" or len(phone) < 11:
            raise ValidationError("لطفا یک شماره تلفن معتبر وارد کنید", code="invalid phone")
        elif password1 != password2:
            raise ValidationError("رمز عبور ها شبیه هم نمی باشند", code="passwords is not same")
        elif User.objects.filter(phone=phone).exists():
            raise ValidationError("این شماره تلفن از قبل وجود دارد", code="phone exists")
        elif email and User.objects.filter(email=email).exists():
            raise ValidationError("این ایمیل از قبل وجود دارد", code="email exists")
        


class LoginForm(forms.Form):
    username = forms.CharField(label="شماره تلفن یا ایمیل", max_length=255, widget=forms.TextInput(attrs={
        "class": "input-style"
        }))
    password = forms.CharField(label="رمز عبور", widget=forms.PasswordInput(attrs={
        "class": "input-style"
    }))

    def clean(self):
        cd = super().clean()
        username = cd.get("username")
        
        user = authenticate(username=username, password=cd.get('password'))

        if user == None:
            raise ValidationError("نام کاربری یا گذرواژه اشتباه می باشد", code="wrong username or password")
        


class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("phone", "email")
        widgets = {
            "phone": forms.TextInput(attrs={
                "class": "input-style"
            }),
            "email": forms.EmailInput(attrs={
                "class": "input-style"
            })
        }
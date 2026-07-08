from django.contrib import admin
from .models import User
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .forms import UserChangeForm, UserCreationForm



class UserAdmin(BaseUserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    search_fields = ("email",)
    ordering = ("email",)
    filter_horizontal = ()


    list_display = ("phone", "email", "is_admin")
    list_filter = ("is_admin",)

    fieldsets = (
        (None, {"fields": ("phone", "password")}),
        ("اطلاعات شخصی", {"fields": ("email",)}),
        ("دسترسی ها", {"fields": ('is_active', 'is_admin')}),
    )

    add_fieldsets = (
        (None, {
            "classes": ('wide',),
            "fields": ("phone", "email", "password1", "password2", "is_active", "is_admin"),
            }),
    )


admin.site.register(User, UserAdmin)
admin.site.unregister(Group)
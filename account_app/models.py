from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager



class UserManager(BaseUserManager):
    def create_user(self, phone, password=None, **extra_fields):
        
        if not phone:
            raise ValueError("شماره تلفن واجب می باشد")
        
        user = self.model(phone=phone, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, phone, password=None, **extra_fields):
        user = self.create_user(phone, password, **extra_fields)
        user.is_admin = True
        user.save(using=self._db)

        return user



class User(AbstractBaseUser):
    email = models.EmailField(verbose_name="آدرس ایمیل", max_length=255, null=True, blank=True)
    phone = models.CharField(verbose_name="شماره تلفن", max_length=20, unique=True)
    is_active = models.BooleanField(verbose_name="کاربر فعال", default=True)
    is_admin = models.BooleanField(verbose_name="ادمین", default=False)

    objects = UserManager()

    USERNAME_FIELD = 'phone'

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربرها"


    def __str__(self):
        return self.phone


    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    @property
    def is_staff(self):
        return self.is_admin
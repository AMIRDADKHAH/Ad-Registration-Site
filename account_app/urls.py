from django.urls import path
from . import views

app_name = "account_app"

urlpatterns = [
    path("logout", views.logoutview, name="logout"),
    path("register", views.RegisterUserView.as_view(), name="register"),
    path("login", views.LoginUserView.as_view(), name="login"),
    path("profile/my-ads", views.MyAdsView.as_view(), name="my_ads"),
    path("profile/my-ads/edit/<int:id>", views.AdUpdateView.as_view(), name="edit_ad"),
    path("profile/my-ads/delete/<int:id>", views.AdDeleteView.as_view(), name="delete_ad"),
    path("profile/edit", views.UserEditView.as_view(), name="user_edit"),
]
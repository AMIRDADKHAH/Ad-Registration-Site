from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views


app_name = "account_app"


urlpatterns = [
    path("user/token", TokenObtainPairView.as_view(), name="token_obtain_pair_api"),
    path("user/token/refresh", TokenRefreshView.as_view(), name="token_refresh_api"),
    path("user/create", views.UserCreateView.as_view(), name="user_create_api"),
    path("user/profile", views.UserProfileView.as_view(), name="user_profile_api"),
    path("users/list", views.UserListView.as_view(), name="user_list_api"),
    path("users/detail/<int:id>", views.UserDetailView.as_view(), name="user_detail_api"),
]
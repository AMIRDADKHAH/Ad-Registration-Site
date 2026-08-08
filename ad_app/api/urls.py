from django.urls import path
from . import views


app_name = "ad_app_api"


urlpatterns = [
    path("category/list", views.CategoryListView.as_view(), name="category_list_api"),
]
from django.urls import path
from . import views


app_name = "ad_app_api"


urlpatterns = [
    # category api url
    path("category/list", views.CategoryListView.as_view(), name="category_list_api"),
    path("category/detail/<int:id>", views.CategoryDetailView.as_view(), name="category_detail_api"),
    path("category/create", views.CategoryCreateView.as_view(), name="category_create_api"),
    path("category/update/<int:id>", views.CategoryUpdateView.as_view(), name="category_update_api"),
    path("category/delete/<int:id>", views.CategoryDeleteView.as_view(), name="category_delete_api"),

    # category form field url
    path("category/form/<int:id>", views.CategoryFormView.as_view(), name="category_form_api"),

    # ad api url
    path("list", views.AdListView.as_view(), name="ad_list_api"),
    path("detail/<int:id>/<str:slug>", views.AdDetailView.as_view(), name="ad_detail_api"),
    path("create", views.AdCreateView.as_view(), name="ad_create_api"),
    path("update/<int:id>", views.AdUpdateView.as_view(), name="ad_update_api"),
    path("delete/<int:id>", views.AdDeleteView.as_view(), name="ad_delete_api"),
    path("search", views.AdSearchView.as_view(), name="ad_search_api"),
]
from django.urls import path
from . import views


app_name = "ad_app"


urlpatterns = [
    path("form/select-category", views.CategorySelectView.as_view(), name="select_category"),
    path("form/select-sub-category/<int:category_id>", views.SubCategorySelectView.as_view(), name="select_sub_category"),
    path("form/<int:sub_category_id>", views.AdFormView.as_view(), name="ad_form"),
    path("category/<int:sub_category_id>", views.CategoryView.as_view(), name="category"),
    path("search", views.SearchView.as_view(), name="search"),
    path("detail/<int:id>/<str:slug>", views.AdDetailView.as_view(), name="detail"),
    path("contact-us", views.MessageCreationView.as_view(), name="contact_us"),
]
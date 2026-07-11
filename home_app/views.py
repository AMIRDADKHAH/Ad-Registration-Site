from django.shortcuts import render
from django.views.generic import ListView
from ad_app.models import Ad




class HomeView(ListView):
    model = Ad
    queryset = model.objects.all().order_by("-updated")
    template_name = "home_app/home.html"
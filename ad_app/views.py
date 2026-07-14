from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from django.views.generic import ListView, View, DetailView, CreateView
from ad_app.models import Category, Type, Ad, Message
from .forms import AdForm, MessageForm
from account_app.mixins import CustomLoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy



class CategorySelectView(CustomLoginRequiredMixin, View):
    template_name = "ad_app/category_form.html"

    def post(self, request, *args, **kwargs):
        return redirect("home_app:home")

    def get(self, request, *args, **kwargs):
        category_id = request.GET.get("category-id")
        if category_id:
            return redirect("ad_app:select_sub_category", category_id=category_id)
        else:
            return render(request, self.template_name)


class SubCategorySelectView(CustomLoginRequiredMixin, View):

    def post(self, request, *args, **kwargs):
        return redirect("home_app:home")
        
    def get(self, request, *args, **kwargs):
        sub_category_id = request.GET.get("sub_category_id")
        if sub_category_id:
            return redirect("ad_app:ad_form", sub_category_id=sub_category_id)
        category_id = kwargs.get("category_id")
        sub_categories = Category.objects.filter(parent=int(category_id))
        return render(request, "ad_app/sub_category_form.html", context={'sub_categories_list': sub_categories})


class AdFormView(CustomLoginRequiredMixin, View):

    def post(self, request, *args, **kwargs):
        sub_category_id = request.POST.get("sub_category")
        sub_category = Category.objects.get(id=sub_category_id)
        list_fields = get_object_or_404(Type, category=sub_category_id)
        ad_form = AdForm(request.POST, request.FILES, list_fields=list_fields.field_list.copy())

        if ad_form.is_valid():
            form = ad_form.save(commit=False)
            form.user = request.user
            form.category = sub_category
            form.save()
            messages.success(request, "آگهی شما با موفقیت ثبت شد!")
            return redirect("home_app:home")
        
        return redirect("home_app:home")
        
        
    def get(self, request, *args, **kwargs):
        sub_category_id = kwargs.get("sub_category_id")
        if sub_category_id:
            sub_category = Category.objects.get(id=sub_category_id)
            list_fields = get_object_or_404(Type, category=sub_category_id)
            ad_form = AdForm(list_fields=list_fields.field_list.copy())
            return render(request, "ad_app/ad_form.html", context={"form": ad_form, "sub_category": sub_category})
        else:
            return redirect("home_app:home")
        


class CategoryView(ListView):
    model = Ad
    template_name = "home_app/home.html"

    def get_queryset(self):
        sub_category_id = self.kwargs.get("sub_category_id")
        return self.model.objects.filter(category=sub_category_id).order_by("-updated")



class SearchView(CategoryView):

    def get_queryset(self):
        q = self.request.GET.get("q")
        return self.model.objects.filter(Q(title__icontains=q) | Q(body__icontains=q))
    


class AdDetailView(DetailView):
    model = Ad
    template_name = "ad_app/ad_detail.html"

    def get_object(self, queryset=None):
        queryset = queryset or self.get_queryset()

        id_ = self.kwargs.get("id")
        slug = self.kwargs.get("slug")
        
        return get_object_or_404(queryset, id=id_, slug=slug)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        ad = self.object
        type_obj = Type.objects.get(category=ad.category)

        context["field_list"] = ad.get_dynamic_fields(type_obj.field_list)

        return context
    


class MessageCreationView(CustomLoginRequiredMixin, CreateView):
    form_class = MessageForm
    model = Message
    template_name = "ad_app/contact_us.html"
    success_url = reverse_lazy("home_app:home")

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, "پیام شما ارسال شد")
        return super().form_valid(form)
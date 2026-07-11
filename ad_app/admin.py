from django.contrib import admin
from . import models



@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "parent")



@admin.register(models.Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ("user", "title", "category")
    list_filter = ("category", "user")
    search_fields = ("title",)



admin.site.register(models.Type)
admin.site.register(models.Color)
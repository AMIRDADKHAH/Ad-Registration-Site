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



@admin.register(models.Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("user", "email", "created")
    list_filter = ("created",)
    search_fields = ("user", "email")



admin.site.register(models.Type)
admin.site.register(models.Color)
admin.site.register(models.Gens)
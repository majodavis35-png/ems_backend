from django.contrib import admin
from .models import DynamicForm, Employee

@admin.register(DynamicForm)
class DynamicFormAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description", "fields", "created_by", "created_at", "updated_at")
    search_fields = ("name", "description", "created_by__username")
    list_filter = ("created_at", "updated_at")


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id", "form", "data", "created_by", "created_at", "updated_at")
    search_fields = ("id", "form__name", "created_by__username")
    list_filter = ("created_at", "updated_at", "form")

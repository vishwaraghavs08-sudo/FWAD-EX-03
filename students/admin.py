from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "register_number", "department", "email")
    search_fields = ("name", "register_number", "department", "email")
    list_filter = ("department",)

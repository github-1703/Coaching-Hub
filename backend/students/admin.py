from django.contrib import admin
from .models import Student
# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
     list_display = (
        "id",
        "name",
        "grade",
        "school_name",
        "phone_number",
        "created_at",
     )
     search_fields = ("name", "school_name", "phone_number")
     list_filter = ("grade", "school_name", "created_at")





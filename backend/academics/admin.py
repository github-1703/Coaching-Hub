
from django.contrib import admin
from .models import Grade, Subject, Batch, Enrollment


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Batch)
class BatchAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "grade", "is_active", "created_at")
    list_filter = ("grade", "is_active")
    search_fields = ("name",)
    filter_horizontal = ("subjects",)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "student",
        "batch",
        "joined_on",
        "left_on",
        "is_active"
    )
    list_filter = ("is_active", "batch")
    search_fields = ("student__name", "batch__name")


# Register your models here.

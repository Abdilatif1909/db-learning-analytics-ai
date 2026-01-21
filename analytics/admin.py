from django.contrib import admin
from .models import Student,SQLTask, Submission

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "enrolled_date")


@admin.register(SQLTask)
class SQLTaskAdmin(admin.ModelAdmin):
    list_display = ("title", "difficulty")


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("student", "task", "is_correct", "attempts", "time_spent", "submitted_at")
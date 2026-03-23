from django.contrib import admin

from .models import Comment, Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "status", "created_by", "assignee", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "description")
    raw_id_fields = ("created_by", "assignee")


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "task", "author", "created_at")
    raw_id_fields = ("task", "author")

from django.contrib.auth.models import User
from django.db import models

from .mixins import TimeStampedMixin
from .enums import TaskStatus


class Task(TimeStampedMixin):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")
    status = models.CharField(
        max_length=20,
        choices=TaskStatus.choices,
        default=TaskStatus.TODO,
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_tasks",
    )
    assignee = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_tasks",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title}"

    def mark_done(self):
        self.status = TaskStatus.DONE
        self.save(update_fields=["status", "updated_at"])


class Comment(TimeStampedMixin):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    body = models.TextField()

    class Meta:
        ordering = ["-created_at"]

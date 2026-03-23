import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status

from tasks.enums import TaskStatus
from tasks.models import Task, Comment


@pytest.mark.django_db
class TestTaskViewSet:
    def test_create(self, auth_client, user):
        resp = auth_client.post(reverse("task-list"), {"title": "task"}, format="json")

        assert resp.status_code == status.HTTP_201_CREATED
        assert Task.objects.filter(title="task").exists()
        assert Task.objects.get(title="task").created_by == user

    def test_list(self, auth_client, user):
        Task.objects.create(title="first task", created_by=user)
        Task.objects.create(title="second task", created_by=user)

        resp = auth_client.get(reverse("task-list"))

        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["count"] == 2

    def test_retrieve(self, auth_client, user):
        task = Task.objects.create(title="task", created_by=user)

        resp = auth_client.get(reverse("task-detail", args=[task.pk]))

        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["title"] == "task"

    def test_complete(self, auth_client, user):
        task = Task.objects.create(title="task", created_by=user)

        resp = auth_client.post(reverse("task-complete", args=[task.pk]))

        assert resp.status_code == status.HTTP_200_OK
        task.refresh_from_db()
        assert task.status == TaskStatus.DONE

    def test_assign(self, auth_client, user):
        task = Task.objects.create(title="task", created_by=user, assignee=None)
        new_user = User.objects.create_user(username="new_user", password="pass")

        resp = auth_client.patch(
            reverse("task-detail", args=[task.pk]),
            {"assignee": new_user.pk},
            format="json",
        )

        assert resp.status_code == status.HTTP_200_OK
        task.refresh_from_db()
        assert task.assignee == new_user


@pytest.mark.django_db
class TestCommentViewSet:
    def test_add_comment(self, auth_client, user):
        task = Task.objects.create(title="task", created_by=user)
        url = reverse("task-comment-list", args=[task.pk])

        resp = auth_client.post(url, {"body": "comment"}, format="json")

        assert resp.status_code == status.HTTP_201_CREATED
        assert Comment.objects.filter(body="comment").exists()

    def test_list_comments(self, auth_client, user):
        task = Task.objects.create(title="task", created_by=user)
        Comment.objects.create(task=task, author=user, body="comment_1")
        Comment.objects.create(task=task, author=user, body="comment_2")

        resp = auth_client.get(reverse("task-comment-list", args=[task.pk]))

        assert resp.status_code == status.HTTP_200_OK
        assert resp.data["count"] == 2

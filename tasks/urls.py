from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CommentViewSet, TaskViewSet

router = DefaultRouter()
router.register(r"tasks", TaskViewSet, basename="task")

comment_list = CommentViewSet.as_view({"get": "list", "post": "create"})
comment_detail = CommentViewSet.as_view({"get": "retrieve", "delete": "destroy"})

urlpatterns = [
    path("", include(router.urls)),
    path("tasks/<int:task_pk>/comments/", comment_list, name="task-comment-list"),
    path(
        "tasks/<int:task_pk>/comments/<int:pk>/",
        comment_detail,
        name="task-comment-detail",
    ),
]

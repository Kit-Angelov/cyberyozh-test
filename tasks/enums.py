from django.db import models


class TaskStatus(models.TextChoices):
    TODO = "todo", "ToDo"
    DONE = "done", "Done"

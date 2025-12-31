from django.db import models
import uuid


class TaskModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    title = models.CharField(max_length=255)
    is_completed = models.BooleanField(default=False)

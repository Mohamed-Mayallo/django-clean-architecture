from uuid import UUID
from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository
from infrastructure.models.task import TaskModel


class DjangoTaskRepository(TaskRepository):

    def get(self, task_id: UUID) -> Task | None:
        obj = TaskModel.objects.filter(id=task_id).first()
        if not obj:
            return None
        return Task(id=obj.id, title=obj.title, is_completed=obj.is_completed)

    def save(self, task: Task) -> None:
        TaskModel.objects.update_or_create(
            id=task.id,
            defaults={
                "title": task.title,
                "is_completed": task.is_completed,
            },
        )

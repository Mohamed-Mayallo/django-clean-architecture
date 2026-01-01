from uuid import UUID

from celery import shared_task

from container.injector import injector
from domain.repositories.task_repository import TaskRepository


@shared_task  # type: ignore[untyped-decorator]
def notify_task_completed(task_id: str) -> None:
    repo = injector.get(TaskRepository)  # type: ignore[type-abstract]
    task = repo.get(UUID(task_id))
    if task and task.is_completed:
        print(f"Task '{task.title}' completed")

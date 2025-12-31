from celery import shared_task
from uuid import UUID
from container.injector import injector
from domain.repositories.task_repository import TaskRepository


@shared_task
def notify_task_completed(task_id: str) -> None:
    repo = injector.get(TaskRepository)
    task = repo.get(UUID(task_id))
    if task and task.is_completed:
        print(f"Task '{task.title}' completed")

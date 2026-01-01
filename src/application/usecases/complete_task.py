from uuid import UUID

from domain.repositories.task_repository import TaskRepository


class CompleteTask:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def execute(self, task_id: UUID) -> None:
        task = self.repo.get(task_id)
        if not task:
            raise ValueError("Task not found")

        completed = task.complete()
        self.repo.save(completed)

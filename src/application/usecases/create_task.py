from uuid import uuid4

from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository

from application.dtos.create_task_dto import CreateTaskDTO


class CreateTask:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def execute(self, dto: CreateTaskDTO) -> Task:
        task = Task(id=uuid4(), title=dto.title)
        print(task, "eeeeeeeeeeee")
        self.repo.save(task)
        return task

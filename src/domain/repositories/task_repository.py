from typing import Protocol
from uuid import UUID

from domain.entities.task import Task


class TaskRepository(Protocol):
    def get(self, task_id: UUID) -> Task | None:
        ...

    def save(self, task: Task) -> None:
        ...

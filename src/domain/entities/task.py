from dataclasses import dataclass, replace
from uuid import UUID

from domain.exceptions.task_exceptions import TaskAlreadyCompleted


@dataclass(frozen=True)
class Task:
    id: UUID
    title: str
    is_completed: bool = False

    def complete(self) -> "Task":
        if self.is_completed:
            raise TaskAlreadyCompleted()
        return replace(self, is_completed=True)

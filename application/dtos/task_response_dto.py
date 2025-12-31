from pydantic import BaseModel
from uuid import UUID


class TaskResponseDTO(BaseModel):
    id: UUID
    title: str
    is_completed: bool

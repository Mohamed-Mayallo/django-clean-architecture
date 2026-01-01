from pydantic import BaseModel, ConfigDict
from uuid import UUID


class TaskResponseDTO(BaseModel):
    id: UUID
    title: str
    is_completed: bool

    model_config = ConfigDict(from_attributes=True)

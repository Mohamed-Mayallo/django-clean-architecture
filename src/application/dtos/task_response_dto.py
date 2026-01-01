from uuid import UUID

from pydantic import BaseModel, ConfigDict


class TaskResponseDTO(BaseModel):
    id: UUID
    title: str
    is_completed: bool

    model_config = ConfigDict(from_attributes=True)

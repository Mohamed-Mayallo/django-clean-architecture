from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from uuid import UUID
from pydantic import ValidationError

from container.injector import injector
from application.dtos.create_task_dto import CreateTaskDTO
from application.usecases.create_task import CreateTask
from application.usecases.complete_task import CompleteTask
from application.dtos.task_response_dto import TaskResponseDTO


class TaskView(APIView):

    def post(self, request: Request) -> Response:
        try:
            dto = CreateTaskDTO(**request.data)
        except ValidationError as e:

            return Response(e.errors(), status=400)

        usecase = injector.get(CreateTask)
        task = usecase.execute(dto)

        return Response(
            TaskResponseDTO.model_validate(task).model_dump(),
            status=status.HTTP_201_CREATED,
        )


class CompleteTaskView(APIView):

    def post(self, _: Request, task_id: str) -> Response:
        usecase = injector.get(CompleteTask)
        usecase.execute(UUID(task_id))
        return Response(status=status.HTTP_204_NO_CONTENT)

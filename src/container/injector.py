from injector import Injector, Module, provider, singleton

from application.usecases.complete_task import CompleteTask
from application.usecases.create_task import CreateTask
from domain.repositories.task_repository import TaskRepository
from persistence.repositories.task_repository_django import DjangoTaskRepository


class AppModule(Module):
    @singleton
    @provider
    def provide_task_repository(self) -> TaskRepository:
        return DjangoTaskRepository()

    @singleton
    @provider
    def provide_create_task(self, repo: TaskRepository) -> CreateTask:
        return CreateTask(repo)

    @singleton
    @provider
    def provide_complete_task(self, repo: TaskRepository) -> CompleteTask:
        return CompleteTask(repo)


injector = Injector([AppModule()])

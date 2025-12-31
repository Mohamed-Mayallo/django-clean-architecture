from django.apps import AppConfig


class DummyConfig(AppConfig):
    name = "dummy"

    def ready(self) -> None:
        import infrastructure.models.task  # noqa

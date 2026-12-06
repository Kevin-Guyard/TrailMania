from types import TracebackType
from typing import Protocol, Self

from .workout_repository import WorkoutRepository


class UnitOfWork(Protocol):
    @property
    def workouts(self) -> WorkoutRepository:
        ...

    def __enter__(self) -> Self:
        ...

    def commit(self) -> None:
        ...

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        ...

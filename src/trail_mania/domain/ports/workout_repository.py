from typing import Protocol

from ..entities import Workout


class WorkoutRepository(Protocol):
    def add(self, workout: Workout) -> None:
        ...

    def get(self, workout_id: int) -> Workout | None:
        ...

    def save(self, workout: Workout) -> None:
        ...

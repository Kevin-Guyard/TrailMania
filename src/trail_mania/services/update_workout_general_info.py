from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime

from ..domain.entities import Workout
from ..domain.ports import UnitOfWork
from .exceptions import WorkoutNotFound


@dataclass(frozen=True, kw_only=True)
class UpdateWorkoutGeneralInfoDto:
    performed_at: datetime
    rpe: int
    comments: str


class UpdateWorkoutGeneralInfo:
    def __init__(self, unit_of_work_factory: Callable[[], UnitOfWork]) -> None:
        self._unit_of_work_factory = unit_of_work_factory

    def execute(
        self,
        *,
        workout_id: int,
        update_workout_general_info_dto: UpdateWorkoutGeneralInfoDto,
    ) -> None:
        unit_of_work: UnitOfWork
        with self._unit_of_work_factory() as unit_of_work:
            workout: Workout | None = unit_of_work.workouts.get(workout_id)

            if workout is None:
                raise WorkoutNotFound(workout_id=workout_id)

            workout.update(
                performed_at=update_workout_general_info_dto.performed_at,
                rpe=update_workout_general_info_dto.rpe,
                comments=update_workout_general_info_dto.comments,
            )

            unit_of_work.workouts.save(workout)
            unit_of_work.commit()

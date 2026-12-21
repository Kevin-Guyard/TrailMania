from collections.abc import Callable
from dataclasses import dataclass

from ..domain.entities import RunningSegment, Workout
from ..domain.enums import MovementType
from ..domain.ports import UnitOfWork
from .exceptions import WorkoutNotFound, WorkoutIsNotRunning, RunningSegmentNotFound


@dataclass(frozen=True, kw_only=True)
class UpdateRunningSegmentDto:
    movement_type: str
    duration_s: int
    distance_m: int
    average_hr_bpm: int | None = None
    maximum_hr_bpm: int | None = None


class UpdateRunningSegment:
    def __init__(self, unit_of_work_factory: Callable[[], UnitOfWork]) -> None:
        self._unit_of_work_factory = unit_of_work_factory

    def execute(
        self,
        *,
        workout_id: int,
        running_segment_id: int,
        update_running_segment_dto: UpdateRunningSegmentDto,
    ) -> None:
        unit_of_work: UnitOfWork
        with self._unit_of_work_factory() as unit_of_work:
            workout: Workout | None = unit_of_work.workouts.get(
                workout_id
            )
            if workout is None:
                raise WorkoutNotFound(workout_id=workout_id)
            if not workout.workout_type.is_running:
                raise WorkoutIsNotRunning(workout_id=workout_id)

            running_segment: RunningSegment | None = workout.get_running_segment(
                running_segment_id=running_segment_id,
            )

            if running_segment is None:
                raise RunningSegmentNotFound(running_segment_id=running_segment_id)

            running_segment.update(
                movement_type=MovementType(update_running_segment_dto.movement_type),
                duration_s=update_running_segment_dto.duration_s,
                distance_m=update_running_segment_dto.distance_m,
                average_hr_bpm=update_running_segment_dto.average_hr_bpm,
                maximum_hr_bpm=update_running_segment_dto.maximum_hr_bpm,
            )

            unit_of_work.workouts.save(workout)
            unit_of_work.commit()

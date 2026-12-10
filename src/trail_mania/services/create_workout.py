from collections.abc import Callable
from dataclasses import asdict

from ..domain.ports import UnitOfWork
from ..domain.factories.workout_factory import (
    RunningSegmentInput,
    RunningSummaryInput,
    WorkoutGeneralInput,
)
from ..domain.factories.workout_factory import create_workout as create_workout_factory
from .dto import (
    CreateRunningSegmentRequest,
    CreateRunningSummaryRequest,
    CreateWorkoutRequest,
)


class CreateWorkout:
    def __init__(self, unit_of_work_factory: Callable[[], UnitOfWork]) -> None:
        self._unit_of_work_factory: Callable[[], UnitOfWork] = (
            unit_of_work_factory
        )

    def execute(
        self,
        *,
        create_workout_request: CreateWorkoutRequest,
        create_running_summary_request: CreateRunningSummaryRequest | None = None,
        create_running_segment_requests: list[CreateRunningSegmentRequest] | None = None,
    ) -> None:
        running_summary_input: RunningSummaryInput | None = (
            RunningSummaryInput(**asdict(create_running_summary_request))
            if create_running_summary_request is not None
            else None
        )
        running_segments_input: list[RunningSegmentInput] | None = (
            [
                RunningSegmentInput(**asdict(create_running_segment_request))
                for create_running_segment_request in create_running_segment_requests
            ]
            if create_running_segment_requests is not None
            else None
        )
        workout_general_input: WorkoutGeneralInput = WorkoutGeneralInput(
            **asdict(create_workout_request)
        )

        workout = create_workout_factory(
            workout_general_data=workout_general_input,
            running_summary_data=running_summary_input,
            running_segments_data=running_segments_input,
        )

        unit_of_work: UnitOfWork
        with self._unit_of_work_factory() as unit_of_work:
            unit_of_work.workouts.add(workout)
            unit_of_work.commit()

from collections.abc import Callable
from dataclasses import asdict, dataclass
from datetime import datetime

from ..domain.ports import UnitOfWork
from ..domain.enums import (
    MovementType,
    Precipitation,
    SegmentRole,
    SkyCondition,
    Terrain,
    WorkoutType,
)
from ..domain.factories.create_workout_factory import (
    CreateRunningSegmentInput,
    CreateRunningSummaryInput,
    CreateWorkoutInput,
    create_workout_factory,
)


@dataclass(frozen=True, kw_only=True)
class CreateRunningSegmentRequest:
    segment_role: SegmentRole
    movement_type: MovementType
    duration_s: int
    distance_m: int
    average_hr_bpm: int | None = None
    maximum_hr_bpm: int | None = None


@dataclass(frozen=True, kw_only=True)
class CreateRunningSummaryRequest:
    terrain: Terrain
    has_hills: bool | None = None
    temperature_c: int | None = None
    sky_condition: SkyCondition | None = None
    precipitation: Precipitation | None = None
    wind_speed_kmh: int | None = None
    incline_pct: float | None = None
    elevation_gain_m: int | None = None
    elevation_loss_m: int | None = None
    time_zone_1_s: int | None = None
    time_zone_2_s: int | None = None
    time_zone_3_s: int | None = None
    time_zone_4_s: int | None = None
    time_zone_5_s: int | None = None


@dataclass(frozen=True, kw_only=True)
class CreateWorkoutRequest:
    workout_type: WorkoutType
    performed_at: datetime
    rpe: int
    comments: str
    create_running_summary_request: CreateRunningSummaryRequest | None = None
    create_running_segment_requests: list[CreateRunningSegmentRequest] | None = None


class CreateWorkout:
    def __init__(self, unit_of_work_factory: Callable[[], UnitOfWork]) -> None:
        self._unit_of_work_factory: Callable[[], UnitOfWork] = (
            unit_of_work_factory
        )

    def execute(
        self,
        *,
        create_workout_request: CreateWorkoutRequest,
    ) -> None:

        create_running_summary_request: CreateRunningSummaryRequest | None = create_workout_request.create_running_summary_request
        create_running_segment_requests: list[CreateRunningSegmentRequest] | None = create_workout_request.create_running_segment_requests

        running_summary_input: CreateRunningSummaryInput | None = (
            CreateRunningSummaryInput(**asdict(create_running_summary_request))
            if create_running_summary_request is not None
            else None
        )
        running_segments_input: list[CreateRunningSegmentInput] | None = (
            [
                CreateRunningSegmentInput(**asdict(create_running_segment_request))
                for create_running_segment_request in create_running_segment_requests
            ]
            if create_running_segment_requests is not None
            else None
        )
        create_workout_input: CreateWorkoutInput = CreateWorkoutInput(
            workout_type=create_workout_request.workout_type,
            performed_at=create_workout_request.performed_at,
            rpe=create_workout_request.rpe,
            comments=create_workout_request.comments,
            create_running_summary_input=running_summary_input,
            create_running_segments_input=running_segments_input,
        )

        workout = create_workout_factory(
            create_workout_input=create_workout_input,
        )

        unit_of_work: UnitOfWork
        with self._unit_of_work_factory() as unit_of_work:
            unit_of_work.workouts.add(workout)
            unit_of_work.commit()

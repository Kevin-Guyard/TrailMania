from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime

from ..domain.entities import RunningSegment, RunningSummary, Workout
from ..domain.enums import (
    MovementType,
    Precipitation,
    SegmentRole,
    SkyCondition,
    Terrain,
    WorkoutType,
)
from ..domain.ports import UnitOfWork


@dataclass(frozen=True, kw_only=True)
class CreateRunningSegmentDto:
    segment_role: str
    movement_type: str
    duration_s: int
    distance_m: int
    average_hr_bpm: int | None = None
    maximum_hr_bpm: int | None = None


@dataclass(frozen=True, kw_only=True)
class CreateRunningSummaryDto:
    terrain: str
    has_hills: bool | None = None
    temperature_c: int | None = None
    sky_condition: str | None = None
    precipitation: str | None = None
    wind_speed_kmh: int | None = None
    incline_pct: float | None = None
    elevation_gain_m: int | None = None
    elevation_loss_m: int | None = None
    time_zone_1_s: int
    time_zone_2_s: int
    time_zone_3_s: int
    time_zone_4_s: int
    time_zone_5_s: int


@dataclass(frozen=True, kw_only=True)
class CreateWorkoutGeneralInfoDto:
    workout_type: str
    performed_at: datetime
    rpe: int
    comments: str


class CreateWorkout:
    def __init__(self, unit_of_work_factory: Callable[[], UnitOfWork]) -> None:
        self._unit_of_work_factory: Callable[[], UnitOfWork] = (
            unit_of_work_factory
        )

    def execute(
        self,
        *,
        create_workout_general_info_dto: CreateWorkoutGeneralInfoDto,
        create_running_summary_dto: CreateRunningSummaryDto | None = None,
        create_running_segment_dtos: list[CreateRunningSegmentDto] | None = None,
    ) -> None:
        running_summary: RunningSummary | None = (
            RunningSummary(
                terrain=Terrain(create_running_summary_dto.terrain),
                has_hills=create_running_summary_dto.has_hills,
                temperature_c=create_running_summary_dto.temperature_c,
                sky_condition=(
                    SkyCondition(create_running_summary_dto.sky_condition)
                    if create_running_summary_dto.sky_condition is not None
                    else None
                ),
                precipitation=(
                    Precipitation(create_running_summary_dto.precipitation)
                    if create_running_summary_dto.precipitation is not None
                    else None
                ),
                wind_speed_kmh=create_running_summary_dto.wind_speed_kmh,
                incline_pct=create_running_summary_dto.incline_pct,
                elevation_gain_m=create_running_summary_dto.elevation_gain_m,
                elevation_loss_m=create_running_summary_dto.elevation_loss_m,
                time_zone_1_s=create_running_summary_dto.time_zone_1_s,
                time_zone_2_s=create_running_summary_dto.time_zone_2_s,
                time_zone_3_s=create_running_summary_dto.time_zone_3_s,
                time_zone_4_s=create_running_summary_dto.time_zone_4_s,
                time_zone_5_s=create_running_summary_dto.time_zone_5_s,
            )
            if create_running_summary_dto is not None
            else None
        )
        running_segments: list[RunningSegment] | None = (
            [
                RunningSegment(
                    segment_role=SegmentRole(create_running_segment_dto.segment_role),
                    movement_type=MovementType(create_running_segment_dto.movement_type),
                    duration_s=create_running_segment_dto.duration_s,
                    distance_m=create_running_segment_dto.distance_m,
                    average_hr_bpm=create_running_segment_dto.average_hr_bpm,
                    maximum_hr_bpm=create_running_segment_dto.maximum_hr_bpm,
                )
                for create_running_segment_dto in create_running_segment_dtos
            ]
            if create_running_segment_dtos is not None
            else None
        )
        workout: Workout = Workout(
            workout_type=WorkoutType(create_workout_general_info_dto.workout_type),
            performed_at=create_workout_general_info_dto.performed_at,
            rpe=create_workout_general_info_dto.rpe,
            comments=create_workout_general_info_dto.comments,
            running_summary=running_summary,
            running_segments=running_segments,
        )

        unit_of_work: UnitOfWork
        with self._unit_of_work_factory() as unit_of_work:
            unit_of_work.workouts.add(workout)
            unit_of_work.commit()

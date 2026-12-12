from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime

from ..domain.entities import RunningSummary, RunningSegment
from ..domain.enums import Precipitation, SkyCondition
from ..domain.ports import UnitOfWork
from .exceptions import WorkoutNotFound


@dataclass(frozen=True, kw_only=True)
class RunningSegmentDetailDto:
    segment_id: int
    segment_role: str
    movement_type: str
    duration_s: int
    distance_m: int
    average_hr_bpm: int | None
    maximum_hr_bpm: int | None


@dataclass(frozen=True, kw_only=True)
class RunningSummaryDetailDto:
    terrain: str
    has_hills: bool | None
    temperature_c: int | None
    sky_condition: str | None
    precipitation: str | None
    wind_speed_kmh: int | None
    incline_pct: float | None
    elevation_gain_m: int | None
    elevation_loss_m: int | None
    time_zone_1_s: int
    time_zone_2_s: int
    time_zone_3_s: int
    time_zone_4_s: int
    time_zone_5_s: int


@dataclass(frozen=True, kw_only=True)
class WorkoutGeneralInfoDetailDto:
    workout_id: int
    workout_type: str
    performed_at: datetime
    rpe: int
    comments: str


class GetWorkoutDetail:
    def __init__(self, unit_of_work_factory: Callable[[], UnitOfWork]) -> None:
        self._unit_of_work_factory = unit_of_work_factory

    def execute(
        self,
        *,
        workout_id: int,
    ) -> tuple[
        WorkoutGeneralInfoDetailDto,
        RunningSummaryDetailDto | None,
        list[RunningSegmentDetailDto] | None,
    ]:
        with self._unit_of_work_factory() as unit_of_work:
            workout = unit_of_work.workouts.get(workout_id)

        if workout is None:
            raise WorkoutNotFound(workout_id=workout_id)

        running_summary: RunningSummary | None = workout.running_summary

        sky_condition: SkyCondition | None = (
            running_summary.sky_condition
            if running_summary is not None
            else None
        )
        precipitation: Precipitation | None = (
            running_summary.precipitation
            if running_summary is not None
            else None
        )

        running_summary_detail_dto: RunningSummaryDetailDto | None = (
            RunningSummaryDetailDto(
                terrain=running_summary.terrain.value,
                has_hills=running_summary.has_hills,
                temperature_c=running_summary.temperature_c,
                sky_condition=sky_condition.value if sky_condition is not None else None,
                precipitation=precipitation.value if precipitation is not None else None,
                wind_speed_kmh=running_summary.wind_speed_kmh,
                incline_pct=running_summary.incline_pct,
                elevation_gain_m=running_summary.elevation_gain_m,
                elevation_loss_m=running_summary.elevation_loss_m,
                time_zone_1_s=running_summary.time_zone_1_s,
                time_zone_2_s=running_summary.time_zone_2_s,
                time_zone_3_s=running_summary.time_zone_3_s,
                time_zone_4_s=running_summary.time_zone_4_s,
                time_zone_5_s=running_summary.time_zone_5_s,
            )
            if running_summary is not None
            else None
        )

        running_segments: tuple[RunningSegment, ...] | None = workout.running_segments

        running_segment_detail_dtos: list[RunningSegmentDetailDto] | None = (
            [
                RunningSegmentDetailDto(
                    segment_id=running_segment.segment_id,
                    segment_role=running_segment.segment_role.value,
                    movement_type=running_segment.movement_type.value,
                    duration_s=running_segment.duration_s,
                    distance_m=running_segment.distance_m,
                    average_hr_bpm=running_segment.average_hr_bpm,
                    maximum_hr_bpm=running_segment.maximum_hr_bpm,
                )
                for running_segment in running_segments
            ]
            if running_segments is not None
            else None
        )

        workout_detail_dto: WorkoutGeneralInfoDetailDto = WorkoutGeneralInfoDetailDto(
            workout_id=workout.workout_id,
            workout_type=workout.workout_type.value,
            performed_at=workout.performed_at,
            rpe=workout.rpe,
            comments=workout.comments,
        )

        return (
            workout_detail_dto,
            running_summary_detail_dto,
            running_segment_detail_dtos,
        )
from collections.abc import Callable
from dataclasses import dataclass

from ..domain.entities import RunningSummary, Workout
from ..domain.enums import Precipitation, SkyCondition
from ..domain.ports import UnitOfWork
from .exceptions import WorkoutIsNotRunning, WorkoutNotFound


@dataclass(frozen=True, kw_only=True)
class UpdateRunningSummaryDto:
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


class UpdateRunningSummary:
    def __init__(self, unit_of_work_factory: Callable[[], UnitOfWork]) -> None:
        self._unit_of_work_factory = unit_of_work_factory

    def execute(
        self,
        *,
        workout_id: int,
        update_running_summary_dto: UpdateRunningSummaryDto,
    ) -> None:
        unit_of_work: UnitOfWork
        with self._unit_of_work_factory() as unit_of_work:
            workout: Workout | None = unit_of_work.workouts.get(workout_id)

            if workout is None:
                raise WorkoutNotFound(workout_id=workout_id)

            running_summary: RunningSummary | None = workout.running_summary

            if not workout.workout_type.is_running or running_summary is None:
                raise WorkoutIsNotRunning(workout_id=workout_id)

            running_summary.update(
                has_hills=update_running_summary_dto.has_hills,
                temperature_c=update_running_summary_dto.temperature_c,
                sky_condition=(
                    SkyCondition(update_running_summary_dto.sky_condition)
                    if update_running_summary_dto.sky_condition is not None
                    else None
                ),
                precipitation=(
                    Precipitation(update_running_summary_dto.precipitation)
                    if update_running_summary_dto.precipitation is not None
                    else None
                ),
                wind_speed_kmh=update_running_summary_dto.wind_speed_kmh,
                incline_pct=update_running_summary_dto.incline_pct,
                elevation_gain_m=update_running_summary_dto.elevation_gain_m,
                elevation_loss_m=update_running_summary_dto.elevation_loss_m,
                time_zone_1_s=update_running_summary_dto.time_zone_1_s,
                time_zone_2_s=update_running_summary_dto.time_zone_2_s,
                time_zone_3_s=update_running_summary_dto.time_zone_3_s,
                time_zone_4_s=update_running_summary_dto.time_zone_4_s,
                time_zone_5_s=update_running_summary_dto.time_zone_5_s,
            )

            unit_of_work.workouts.save(workout)
            unit_of_work.commit()
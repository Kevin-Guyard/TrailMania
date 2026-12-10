from dataclasses import dataclass
from datetime import datetime

from ..entities.running_segment import RunningSegment
from ..entities.running_summary import RunningSummary
from ..entities.workout import Workout
from ..enums import (
    MovementType,
    Precipitation,
    SegmentRole,
    SkyCondition,
    Terrain,
    WorkoutType,
)
from ..exceptions import DomainMissingParameterError


@dataclass(frozen=True, kw_only=True)
class RunningSegmentInput:
    segment_role: SegmentRole
    movement_type: MovementType
    duration_s: int
    distance_m: int
    average_hr_bpm: int | None = None
    maximum_hr_bpm: int | None = None


def create_workout_factory(
    *,
    workout_type: WorkoutType,
    performed_at: datetime,
    rpe: int,
    comments: str,
    terrain: Terrain | None = None,
    has_hills: bool | None = None,
    temperature_c: int | None = None,
    sky_condition: SkyCondition | None = None,
    precipitation: Precipitation | None = None,
    wind_speed_kmh: int | None = None,
    incline_pct: float | None = None,
    elevation_gain_m: int | None = None,
    elevation_loss_m: int | None = None,
    time_zone_1_s: int | None = None,
    time_zone_2_s: int | None = None,
    time_zone_3_s: int | None = None,
    time_zone_4_s: int | None = None,
    time_zone_5_s: int | None = None,
    running_segments_data: list[RunningSegmentInput] | None = None,
) -> Workout:

    if workout_type.is_running:
        if terrain is None:
            raise DomainMissingParameterError(parameter_name="terrain")
        if time_zone_1_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_1_s")
        if time_zone_2_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_2_s")
        if time_zone_3_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_3_s")
        if time_zone_4_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_4_s")
        if time_zone_5_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_5_s")

        running_summary: RunningSummary | None = RunningSummary(
            terrain=terrain,
            has_hills=has_hills,
            temperature_c=temperature_c,
            sky_condition=sky_condition,
            precipitation=precipitation,
            wind_speed_kmh=wind_speed_kmh,
            incline_pct=incline_pct,
            elevation_gain_m=elevation_gain_m,
            elevation_loss_m=elevation_loss_m,
            time_zone_1_s=time_zone_1_s,
            time_zone_2_s=time_zone_2_s,
            time_zone_3_s=time_zone_3_s,
            time_zone_4_s=time_zone_4_s,
            time_zone_5_s=time_zone_5_s,
        )
        running_segments: list[RunningSegment] | None = (
            [
                RunningSegment(
                    segment_role=running_segment_data.segment_role,
                    movement_type=running_segment_data.movement_type,
                    duration_s=running_segment_data.duration_s,
                    distance_m=running_segment_data.distance_m,
                    average_hr_bpm=running_segment_data.average_hr_bpm,
                    maximum_hr_bpm=running_segment_data.maximum_hr_bpm,
                )
                for running_segment_data in running_segments_data
            ]
            if running_segments_data is not None
            else None
        )
    else:
        running_summary = None
        running_segments = None

    workout: Workout = Workout(
        workout_type=workout_type,
        performed_at=performed_at,
        rpe=rpe,
        comments=comments,
        running_summary=running_summary,
        running_segments=running_segments,
    )

    return workout

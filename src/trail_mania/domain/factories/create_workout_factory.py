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
from ..exceptions import DomainMissingParameterError, DomainUnexpectedParameterError


@dataclass(frozen=True, kw_only=True)
class CreateRunningSegmentInput:
    segment_role: SegmentRole
    movement_type: MovementType
    duration_s: int
    distance_m: int
    average_hr_bpm: int | None = None
    maximum_hr_bpm: int | None = None


@dataclass(frozen=True, kw_only=True)
class CreateRunningSummaryInput:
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
class CreateWorkoutInput:
    workout_type: WorkoutType
    performed_at: datetime
    rpe: int
    comments: str
    create_running_summary_input: CreateRunningSummaryInput | None = None
    create_running_segments_input: list[CreateRunningSegmentInput] | None = None


def create_workout_factory(
    *,
    create_workout_input: CreateWorkoutInput,
) -> Workout:
    running_summary_data: CreateRunningSummaryInput | None = create_workout_input.create_running_summary_input
    running_segments_data: list[CreateRunningSegmentInput] | None = create_workout_input.create_running_segments_input

    if create_workout_input.workout_type.is_running:
        if running_summary_data is None:
            raise DomainMissingParameterError(parameter_name="running_summary")
        if running_summary_data.time_zone_1_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_1_s")
        if running_summary_data.time_zone_2_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_2_s")
        if running_summary_data.time_zone_3_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_3_s")
        if running_summary_data.time_zone_4_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_4_s")
        if running_summary_data.time_zone_5_s is None:
            raise DomainMissingParameterError(parameter_name="time_zone_5_s")

        running_summary: RunningSummary | None = RunningSummary(
            terrain=running_summary_data.terrain,
            has_hills=running_summary_data.has_hills,
            temperature_c=running_summary_data.temperature_c,
            sky_condition=running_summary_data.sky_condition,
            precipitation=running_summary_data.precipitation,
            wind_speed_kmh=running_summary_data.wind_speed_kmh,
            incline_pct=running_summary_data.incline_pct,
            elevation_gain_m=running_summary_data.elevation_gain_m,
            elevation_loss_m=running_summary_data.elevation_loss_m,
            time_zone_1_s=running_summary_data.time_zone_1_s,
            time_zone_2_s=running_summary_data.time_zone_2_s,
            time_zone_3_s=running_summary_data.time_zone_3_s,
            time_zone_4_s=running_summary_data.time_zone_4_s,
            time_zone_5_s=running_summary_data.time_zone_5_s,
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
        if running_summary_data is not None:
            raise DomainUnexpectedParameterError(parameter_name="running_summary")
        if running_segments_data is not None:
            raise DomainUnexpectedParameterError(parameter_name="running_segments")
        running_summary = None
        running_segments = None

    workout: Workout = Workout(
        workout_type=create_workout_input.workout_type,
        performed_at=create_workout_input.performed_at,
        rpe=create_workout_input.rpe,
        comments=create_workout_input.comments,
        running_summary=running_summary,
        running_segments=running_segments,
    )

    return workout

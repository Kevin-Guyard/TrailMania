from decimal import Decimal
from sqlalchemy.exc import DataError, IntegrityError, OperationalError
from sqlalchemy.orm import Session

from ...domain.entities import RunningSegment, RunningSummary, Workout
from ..exceptions import DataReadError, PersistenceError
from .models import RunningSegmentDbModel, RunningSummaryDbModel, WorkoutDbModel


class SqlAlchemyWorkoutRepository:
    def __init__(self, session: Session) -> None:
        self._session: Session = session

    def add(self, workout: Workout) -> None:
        workout_db_model: WorkoutDbModel = WorkoutDbModel(
            workout_type=workout.workout_type,
            performed_at=workout.performed_at,
            rpe=workout.rpe,
            comments=workout.comments,
        )
        if workout.running_summary is not None:
            workout_db_model.running_summary = RunningSummaryDbModel(
                terrain=workout.running_summary.terrain,
                has_hills=workout.running_summary.has_hills,
                temperature_c=workout.running_summary.temperature_c,
                sky_condition=workout.running_summary.sky_condition,
                precipitation=workout.running_summary.precipitation,
                wind_speed_kmh=workout.running_summary.wind_speed_kmh,
                incline_pct=workout.running_summary.incline_pct,
                elevation_gain_m=workout.running_summary.elevation_gain_m,
                elevation_loss_m=workout.running_summary.elevation_loss_m,
                time_zone_1_s=workout.running_summary.time_zone_1_s,
                time_zone_2_s=workout.running_summary.time_zone_2_s,
                time_zone_3_s=workout.running_summary.time_zone_3_s,
                time_zone_4_s=workout.running_summary.time_zone_4_s,
                time_zone_5_s=workout.running_summary.time_zone_5_s,
            )

        if workout.running_segments is not None:
            workout_db_model.running_segments = [
                RunningSegmentDbModel(
                    position=i,
                    segment_role=running_segment.segment_role,
                    movement_type=running_segment.movement_type,
                    duration_s=running_segment.duration_s,
                    distance_m=running_segment.distance_m,
                    average_hr_bpm=running_segment.average_hr_bpm,
                    maximum_hr_bpm=running_segment.maximum_hr_bpm,
                )
                for i, running_segment in enumerate(workout.running_segments)
            ]

        try:
            self._session.add(workout_db_model)
            self._session.flush()
        except (DataError, IntegrityError, OperationalError) as error:
            raise PersistenceError("Could not insert the workout aggregate.") from error

    def get(self, workout_id: int) -> Workout | None:
        try:
            workout_row: WorkoutDbModel | None = self._session.get(WorkoutDbModel, workout_id)

            if workout_row is None:
                return None

            running_summary_row: RunningSummaryDbModel | None = (
                workout_row.running_summary
                if workout_row.workout_type.is_running
                else None
            )
            running_segment_rows: list[RunningSegmentDbModel] | None = (
                workout_row.running_segments
                if workout_row.workout_type.is_running
                else None
            )
        except OperationalError as error:
            raise DataReadError(f"Could not read workout {workout_id}.") from error

        running_summary: RunningSummary | None = (
            RunningSummary(
                terrain=running_summary_row.terrain,
                has_hills=running_summary_row.has_hills,
                temperature_c=running_summary_row.temperature_c,
                sky_condition=running_summary_row.sky_condition,
                precipitation=running_summary_row.precipitation,
                wind_speed_kmh=running_summary_row.wind_speed_kmh,
                incline_pct=(
                    float(running_summary_row.incline_pct)
                    if running_summary_row.incline_pct is not None
                    else None
                ),
                elevation_gain_m=running_summary_row.elevation_gain_m,
                elevation_loss_m=running_summary_row.elevation_loss_m,
                time_zone_1_s=running_summary_row.time_zone_1_s,
                time_zone_2_s=running_summary_row.time_zone_2_s,
                time_zone_3_s=running_summary_row.time_zone_3_s,
                time_zone_4_s=running_summary_row.time_zone_4_s,
                time_zone_5_s=running_summary_row.time_zone_5_s,
            )
            if running_summary_row is not None
            else None
        )
        running_segments: list[RunningSegment] | None = (
            [
                RunningSegment(
                    segment_id=running_segment_row.id,
                    segment_role=running_segment_row.segment_role,
                    movement_type=running_segment_row.movement_type,
                    duration_s=running_segment_row.duration_s,
                    distance_m=running_segment_row.distance_m,
                    average_hr_bpm=running_segment_row.average_hr_bpm,
                    maximum_hr_bpm=running_segment_row.maximum_hr_bpm,
                )
                for running_segment_row in running_segment_rows
            ]
            if running_segment_rows is not None
            else None
        )
        workout: Workout = Workout(
            workout_id=workout_row.id,
            workout_type=workout_row.workout_type,
            performed_at=workout_row.performed_at,
            rpe=workout_row.rpe,
            comments=workout_row.comments,
            running_summary=running_summary,
            running_segments=running_segments,
        )

        return workout

    def save(self, workout: Workout) -> None:
        try:
            workout_row: WorkoutDbModel | None = self._session.get(
                WorkoutDbModel,
                workout.workout_id,
            )

            if workout_row is None:
                raise PersistenceError(
                    f"Workout {workout.workout_id} no longer exists."
                )

            workout_row.performed_at = workout.performed_at
            workout_row.rpe = workout.rpe
            workout_row.comments = workout.comments

            running_summary = workout.running_summary

            if running_summary is not None:

                running_summary_row = workout_row.running_summary

                if running_summary_row is None:
                    raise PersistenceError(
                        f"Running summary missing for workout {workout.workout_id}."
                    )

                running_summary_row.has_hills = running_summary.has_hills
                running_summary_row.temperature_c = running_summary.temperature_c
                running_summary_row.sky_condition = running_summary.sky_condition
                running_summary_row.precipitation = running_summary.precipitation
                running_summary_row.wind_speed_kmh = running_summary.wind_speed_kmh
                running_summary_row.incline_pct = (
                    Decimal(str(running_summary.incline_pct))
                    if running_summary.incline_pct is not None
                    else None
                )
                running_summary_row.elevation_gain_m = running_summary.elevation_gain_m
                running_summary_row.elevation_loss_m = running_summary.elevation_loss_m
                running_summary_row.time_zone_1_s = running_summary.time_zone_1_s
                running_summary_row.time_zone_2_s = running_summary.time_zone_2_s
                running_summary_row.time_zone_3_s = running_summary.time_zone_3_s
                running_summary_row.time_zone_4_s = running_summary.time_zone_4_s
                running_summary_row.time_zone_5_s = running_summary.time_zone_5_s

            running_segments = workout.running_segments

            if running_segments is not None:
                for segment in running_segments:
                    segment_row: RunningSegmentDbModel | None = self._session.get(
                        RunningSegmentDbModel,
                        segment.segment_id,
                    )

                    if segment_row is None:
                        raise PersistenceError(
                            f"Running segment {segment.segment_id} no longer exists."
                        )

                    if segment_row.workout_id != workout.workout_id:
                        raise PersistenceError(
                            f"Running segment {segment.segment_id} does not belong "
                            f"to workout {workout.workout_id}."
                        )

                    segment_row.movement_type = segment.movement_type
                    segment_row.duration_s = segment.duration_s
                    segment_row.distance_m = segment.distance_m
                    segment_row.average_hr_bpm = segment.average_hr_bpm
                    segment_row.maximum_hr_bpm = segment.maximum_hr_bpm

            self._session.flush()

        except (DataError, IntegrityError, OperationalError) as error:
            raise PersistenceError(
                "Could not update the workout aggregate."
            ) from error
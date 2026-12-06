from decimal import Decimal

from sqlalchemy.exc import DataError, IntegrityError, OperationalError
from sqlalchemy.orm import Session

from ...domain.entities import Workout
from ..exceptions import PersistenceError
from .models import RunningSegment as RunningSegmentDbModel
from .models import RunningSummary as RunningSummaryDbModel
from .models import Workout as WorkoutDbModel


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
                    maximum_hr_bpm=running_segment.maximum_hr_bpm
                )
                for i, running_segment in enumerate(workout.running_segments)
            ]

        try:
            self._session.add(workout_db_model)
            self._session.flush()
        except (DataError, IntegrityError, OperationalError) as error:
            raise PersistenceError("Could not insert the workout aggregate.")

        if workout_db_model.id is None:
            raise PersistenceError("The inserted workout identity is unavailable after flush.")

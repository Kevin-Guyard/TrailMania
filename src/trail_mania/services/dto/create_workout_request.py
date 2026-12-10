from dataclasses import dataclass
from datetime import datetime

from ...domain.enums import WorkoutType


@dataclass(frozen=True, kw_only=True)
class CreateWorkoutRequest:
    workout_type: WorkoutType
    performed_at: datetime
    rpe: int
    comments: str
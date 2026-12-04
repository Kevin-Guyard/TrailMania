from collections.abc import Sequence
from datetime import datetime

from .running_segment import RunningSegment
from .running_summary import RunningSummary
from ..enums import WorkoutType


class Workout:
    def __init__(
        self,
        *,
        workout_id: int | None = None,
        workout_type: WorkoutType,
        performed_at: datetime,
        rpe: int,
        comments: str,
        running_summary: RunningSummary | None = None,
        running_segments: Sequence[RunningSegment] | None = None,
    ) -> None:
        self._workout_id: int | None = workout_id
        self._workout_type: WorkoutType = workout_type
        self._performed_at: datetime = performed_at
        self._rpe: int = rpe
        self._comments: str = comments
        self._running_summary: RunningSummary | None = running_summary
        self._running_segments: Sequence[RunningSegment] | None = running_segments
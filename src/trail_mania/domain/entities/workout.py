from datetime import date, datetime

from .. import constraints
from ..enums import SegmentRole, WorkoutType
from ..exceptions import (
    DomainFutureDatetimeError,
    DomainMissingParameterError,
    DomainNoEffortSegmentProvidedError,
    DomainNonNaiveDatetimeError,
    DomainNotPersistedError,
    DomainOutOfRangeError,
    DomainUnexpectedParameterError,
)
from .running_segment import RunningSegment
from .running_summary import RunningSummary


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
        running_segments: list[RunningSegment] | None = None,
    ) -> None:
        self._workout_id: int | None = workout_id
        self._workout_type: WorkoutType = workout_type
        self._performed_at: datetime = performed_at
        self._rpe: int = rpe
        self._comments: str = comments
        self._running_summary: RunningSummary | None = running_summary
        self._running_segments: list[RunningSegment] | None = running_segments

        self._validate()

    @property
    def workout_id(self) -> int:
        if self._workout_id is None:
            raise DomainNotPersistedError(parameter_name="workout_id")
        return self._workout_id

    @property
    def workout_type(self) -> WorkoutType:
        return self._workout_type

    @property
    def performed_at(self) -> datetime:
        return self._performed_at

    @property
    def rpe(self) -> int:
        return self._rpe

    @property
    def comments(self) -> str:
        return self._comments

    @property
    def running_summary(self) -> RunningSummary | None:
        return self._running_summary

    @property
    def running_segments(self) -> tuple[RunningSegment, ...] | None:
        if self._running_segments is None:
            return None
        return tuple(self._running_segments)

    def get_running_segment(self, running_segment_id: int) -> RunningSegment | None:
        if self._running_segments is None:
            return None

        for segment in self._running_segments:
            if segment.segment_id == running_segment_id:
                return segment

        return None

    def update(
        self,
        *,
        performed_at: datetime,
        rpe: int,
        comments: str
    ) -> None:
        self._performed_at: datetime = performed_at
        self._rpe: int = rpe
        self._comments: str = comments

        self._validate()

    def _validate(self) -> None:
        # Check types
        if self._workout_id is not None and type(self._workout_id) is not int:
            raise TypeError(
                f"workout_id must be a int or None, got {type(self._workout_id).__name__}",
            )
        if not isinstance(self._workout_type, WorkoutType):
            raise TypeError(
                "workout_type must be an instance of WorkoutType, "
                f"got {type(self._workout_type).__name__}",
            )
        if not isinstance(self._performed_at, datetime):
            raise TypeError(
                "performed_at must be a datetime.datetime, "
                f"got {type(self._performed_at).__name__}",
            )
        if type(self._rpe) is not int:
            raise TypeError(
                f"rpe must be a int, got {type(self._rpe).__name__}",
            )
        if not isinstance(self._comments, str):
            raise TypeError(
                f"comments must be a str, got {type(self._comments).__name__}",
            )
        if (
            self._running_summary is not None
            and not isinstance(self._running_summary, RunningSummary)
        ):
            raise TypeError(
                "running_summary must be an instance of RunningSummary or None, "
                f"got {type(self._running_summary).__name__}",
            )
        if self._running_segments is not None:
            if not isinstance(self._running_segments, list):
                raise TypeError(
                    "running_segments must be a list, "
                    f"got {type(self._running_segments).__name__}",
                )
            if not all(
                isinstance(running_segment, RunningSegment)
                for running_segment in self._running_segments
            ):
                types = {
                    type(running_segment).__name__
                    for running_segment
                    in self._running_segments
                }
                raise TypeError(
                    f"running_segments must be a list of instance of RunningSegment, got {types}",
                )

        # Check values
        if self._workout_id is not None and self._workout_id < 0:
            raise DomainOutOfRangeError(
                parameter_name="workout_id",
                accepted_range=(0, float("inf")),
                value=self._workout_id,
            )
        if self._performed_at.utcoffset() is not None:
            raise DomainNonNaiveDatetimeError(parameter_name="performed_at")
        if not self._performed_at.date() <= date.today():
            raise DomainFutureDatetimeError(parameter_name="performed_at")
        if not constraints.RPE_MIN <= self._rpe <= constraints.RPE_MAX:
            raise DomainOutOfRangeError(
                parameter_name="rpe",
                accepted_range=(constraints.RPE_MIN, constraints.RPE_MAX),
                value=self._rpe,
            )

        # Check running values
        if self._workout_type.is_running:
            if self._running_summary is None:
                raise DomainMissingParameterError(parameter_name="running_summary")
            if self._running_segments is None:
                raise DomainMissingParameterError(parameter_name="running_segments")
            if not any(
                running_segment.segment_role == SegmentRole.EFFORT
                for running_segment in self._running_segments
            ):
                raise DomainNoEffortSegmentProvidedError()
        # Check non-running values
        else:
            if self._running_summary is not None:
                raise DomainUnexpectedParameterError(parameter_name="running_summary")
            if self._running_segments is not None:
                raise DomainUnexpectedParameterError(parameter_name="running_segments")

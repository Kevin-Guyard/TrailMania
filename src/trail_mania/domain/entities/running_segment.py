from .. import constraints
from ..enums import MovementType, SegmentRole
from ..exceptions import (
    DomainInvalidHrOrderError,
    DomainMissingParameterError,
    DomainNotPersistedError,
    DomainOutOfRangeError,
    DomainUnexpectedParameterError,
)


class RunningSegment:
    def __init__(
        self,
        *,
        segment_id: int | None = None,
        segment_role: SegmentRole,
        movement_type: MovementType,
        duration_s: int,
        distance_m: int,
        average_hr_bpm: int | None = None,
        maximum_hr_bpm: int | None = None,
    ) -> None:
        self._segment_id: int | None = segment_id
        self._segment_role: SegmentRole = segment_role
        self._movement_type: MovementType = movement_type
        self._duration_s: int = duration_s
        self._distance_m: int = distance_m
        self._average_hr_bpm: int | None = average_hr_bpm
        self._maximum_hr_bpm: int | None = maximum_hr_bpm

        self._validate()

    def update(
        self,
        *,
        movement_type: MovementType,
        duration_s: int,
        distance_m: int,
        average_hr_bpm: int | None = None,
        maximum_hr_bpm: int | None = None,
    ) -> None:
        self._movement_type: MovementType = movement_type
        self._duration_s: int = duration_s
        self._distance_m: int = distance_m
        self._average_hr_bpm: int | None = average_hr_bpm
        self._maximum_hr_bpm: int | None = maximum_hr_bpm

        self._validate()

    @property
    def segment_id(self) -> int:
        if self._segment_id is None:
            raise DomainNotPersistedError(parameter_name="segment_id")
        return self._segment_id

    @property
    def segment_role(self) -> SegmentRole:
        return self._segment_role

    @property
    def movement_type(self) -> MovementType:
        return self._movement_type

    @property
    def duration_s(self) -> int:
        return self._duration_s

    @property
    def distance_m(self) -> int:
        return self._distance_m

    @property
    def average_hr_bpm(self) -> int | None:
        return self._average_hr_bpm

    @property
    def maximum_hr_bpm(self) -> int | None:
        return self._maximum_hr_bpm

    def _validate(self) -> None:
        # Check types
        if self._segment_id is not None and type(self._segment_id) is not int:
            raise TypeError(
                f"segment_id must be a int or None, got {type(self._segment_id).__name__}",
            )
        if not isinstance(self._segment_role, SegmentRole):
            raise TypeError(
                "segment_role must be an instance of SegmentRole, "
                f"got {type(self._segment_role).__name__}",
            )
        if not isinstance(self._movement_type, MovementType):
            raise TypeError(
                "movement_type must be an instance of MovementType, "
                f"got {type(self._movement_type).__name__}",
            )
        if type(self._duration_s) is not int:
            raise TypeError(
                f"duration_s must be a int, got {type(self._duration_s).__name__}",
            )
        if type(self._distance_m) is not int:
            raise TypeError(
                f"distance_m must be a int, got {type(self._distance_m).__name__}",
            )
        if self._average_hr_bpm is not None and type(self._average_hr_bpm) is not int:
            raise TypeError(
                f"average_hr_bpm must be a int or None, got {type(self._average_hr_bpm).__name__}",
            )
        if self._maximum_hr_bpm is not None and type(self._maximum_hr_bpm) is not int:
            raise TypeError(
                f"maximum_hr_bpm must be a int or None, got {type(self._maximum_hr_bpm).__name__}",
            )

        # Check values
        if self._segment_id is not None and self._segment_id < 0:
            raise DomainOutOfRangeError(
                parameter_name="segment_id",
                accepted_range=(0, float("inf")),
                value=self._segment_id,
            )
        if not constraints.DURATION_S_MIN <= self._duration_s <= constraints.DURATION_S_MAX:
            raise DomainOutOfRangeError(
                parameter_name="duration_s",
                accepted_range=(constraints.DURATION_S_MIN, constraints.DURATION_S_MAX),
                value=self._duration_s,
            )
        if not constraints.DISTANCE_M_MIN <= self._distance_m <= constraints.DISTANCE_M_MAX:
            raise DomainOutOfRangeError(
                parameter_name="distance_m",
                accepted_range=(constraints.DISTANCE_M_MIN, constraints.DISTANCE_M_MAX),
                value=self._distance_m,
            )

        # Check value for effort segment
        if self._segment_role == SegmentRole.EFFORT:
            if self._average_hr_bpm is None:
                raise DomainMissingParameterError(parameter_name="average_hr_bpm")
            if self._maximum_hr_bpm is None:
                raise DomainMissingParameterError(parameter_name="maximum_hr_bpm")
            if not constraints.HR_BPM_MIN <= self._average_hr_bpm <= constraints.HR_BPM_MAX:
                raise DomainOutOfRangeError(
                    parameter_name="average_hr_bpm",
                    accepted_range=(constraints.HR_BPM_MIN, constraints.HR_BPM_MAX),
                    value=self._average_hr_bpm,
                )
            if not constraints.HR_BPM_MIN <= self._maximum_hr_bpm <= constraints.HR_BPM_MAX:
                raise DomainOutOfRangeError(
                    parameter_name="maximum_hr_bpm",
                    accepted_range=(constraints.HR_BPM_MIN, constraints.HR_BPM_MAX),
                    value=self._maximum_hr_bpm,
                )
            if not self._average_hr_bpm <= self._maximum_hr_bpm:
                raise DomainInvalidHrOrderError()
        # Check value for non effort segment
        else:
            if self._average_hr_bpm is not None:
                raise DomainUnexpectedParameterError(parameter_name="average_hr_bpm")
            if self._maximum_hr_bpm is not None:
                raise DomainUnexpectedParameterError(parameter_name="maximum_hr_bpm")

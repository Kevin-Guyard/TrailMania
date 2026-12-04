from ..enums import MovementType, SegmentRole


class RunningSegment:
    def __init__(
        self,
        *,
        segment_id: int | None = None,
        segment_role: SegmentRole,
        movement_type: MovementType,
        duration_s: int,
        distance_m: int,
        average_heart_rate_bpm: int | None = None,
        maximum_heart_rate_bpm: int | None = None,
    ) -> None:
        self._segment_id: int | None = segment_id
        self._segment_role: SegmentRole = segment_role
        self._movement_type: MovementType = movement_type
        self._duration_s: int = duration_s
        self._distance_m: int = distance_m
        self._average_heart_rate_bpm: int | None = average_heart_rate_bpm
        self._maximum_heart_rate_bpm: int | None = maximum_heart_rate_bpm
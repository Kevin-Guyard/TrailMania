from dataclasses import dataclass

from ...domain.enums import MovementType, SegmentRole


@dataclass(frozen=True, kw_only=True)
class CreateRunningSegmentRequest:
    segment_role: SegmentRole
    movement_type: MovementType
    duration_s: int
    distance_m: int
    average_hr_bpm: int | None = None
    maximum_hr_bpm: int | None = None
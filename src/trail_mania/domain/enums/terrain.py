from enum import StrEnum
from typing import Never

from ..exceptions import DomainInvalidEnumConversionError


class Terrain(StrEnum):
    ROAD = "road"
    RUNNABLE_TRAIL = "runnable trail"
    TECHNICAL_TRAIL = "technical trail"
    TREADMILL = "treadmill"

    @classmethod
    def _missing_(cls, value: object) -> Never:
        raise DomainInvalidEnumConversionError("Terrain", value)

    @property
    def is_outdoor(self) -> bool:
        return self in (Terrain.ROAD, Terrain.RUNNABLE_TRAIL, Terrain.TECHNICAL_TRAIL)

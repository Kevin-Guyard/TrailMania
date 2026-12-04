from enum import StrEnum


class Terrain(StrEnum):
    ROAD = "road"
    RUNNABLE_TRAIL = "runnable trail"
    TECHNICAL_TRAIL = "technical trail"
    TREADMILL = "treadmill"

    @property
    def is_outdoor(self) -> bool:
        return self in (Terrain.ROAD, Terrain.RUNNABLE_TRAIL, Terrain.TECHNICAL_TRAIL)

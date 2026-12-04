from enum import StrEnum


class WorkoutType(StrEnum):
    LONG_RUN = "long run"
    EASY_RUN = "easy run"
    STEADY_RUN = "steady run"
    THRESHOLD = "threshold"
    VO2MAX = "vo2max"
    LEG_STRENGTH = "leg strength"

    @property
    def is_running(self) -> bool:
        return self in (
            WorkoutType.LONG_RUN,
            WorkoutType.EASY_RUN,
            WorkoutType.STEADY_RUN,
            WorkoutType.THRESHOLD,
            WorkoutType.VO2MAX,
        )

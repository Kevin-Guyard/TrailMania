from typing import Final

TEMPERATURE_C_MIN: Final[int] = -50
TEMPERATURE_C_MAX: Final[int] = 50

WIND_SPEED_KMH_MIN: Final[int] = 0
WIND_SPEED_KMH_MAX: Final[int] = 200

TIME_HR_ZONES_S_MIN: Final[int] = 0
TIME_HR_ZONES_S_MAX: Final[int] = 359999  # 99 hours 59 minutes 59 seconds

HR_BPM_MIN: Final[int] = 20
HR_BPM_MAX: Final[int] = 220

DURATION_S_MIN: Final[int] = 1
DURATION_S_MAX: Final[int] = 359999  # 99 hours 59 minutes 59 seconds

DISTANCE_M_MIN: Final[int] = 1
DISTANCE_M_MAX: Final[int] = 999999  # 999.999 km

ELEVATION_M_MIN: Final[int] = 0
ELEVATION_M_MAX: Final[int] = 99999

INCLINE_PCT_MIN: Final[float] = 0.0
INCLINE_PCT_MAX: Final[float] = 45.0
INCLINE_PCT_N_DECIMALS: Final[int] = 1

RPE_MIN: Final[int] = 0
RPE_MAX: Final[int] = 10

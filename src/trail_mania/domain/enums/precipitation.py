from enum import StrEnum


class Precipitation(StrEnum):
    NONE = "none"
    DRIZZLE = "drizzle"
    LIGHT_RAIN = "light rain"
    MODERATE_RAIN = "moderate rain"
    HEAVY_RAIN = "heavy rain"
    RAIN_AND_SNOW = "rain and snow"
    SNOW = "snow"

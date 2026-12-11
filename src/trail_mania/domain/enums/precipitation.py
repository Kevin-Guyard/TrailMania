from enum import StrEnum
from typing import Never

from ..exceptions import DomainInvalidEnumConversionError


class Precipitation(StrEnum):
    NONE = "none"
    DRIZZLE = "drizzle"
    LIGHT_RAIN = "light rain"
    MODERATE_RAIN = "moderate rain"
    HEAVY_RAIN = "heavy rain"
    RAIN_AND_SNOW = "rain and snow"
    SNOW = "snow"

    @classmethod
    def _missing_(cls, value: object) -> Never:
        raise DomainInvalidEnumConversionError("Precipitation", value)

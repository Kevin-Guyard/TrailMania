from enum import StrEnum
from typing import Never

from ..exceptions import DomainInvalidEnumConversionError


class SkyCondition(StrEnum):
    CLEAR = "clear"
    PARTLY_CLOUDY = "partly cloudy"
    OVERCAST = "overcast"

    @classmethod
    def _missing_(cls, value: object) -> Never:
        raise DomainInvalidEnumConversionError("SkyCondition", value)

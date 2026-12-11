from enum import StrEnum
from typing import Never

from ..exceptions import DomainInvalidEnumConversionError


class MovementType(StrEnum):
    WALK = "walk"
    RUN = "run"

    @classmethod
    def _missing_(cls, value: object) -> Never:
        raise DomainInvalidEnumConversionError("MovementType", value)

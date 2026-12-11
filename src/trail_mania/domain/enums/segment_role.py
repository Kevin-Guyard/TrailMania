from enum import StrEnum
from typing import Never

from ..exceptions import DomainInvalidEnumConversionError


class SegmentRole(StrEnum):
    EFFORT = "effort"
    RECOVERY = "recovery"

    @classmethod
    def _missing_(cls, value: object) -> Never:
        raise DomainInvalidEnumConversionError("SegmentRole", value)

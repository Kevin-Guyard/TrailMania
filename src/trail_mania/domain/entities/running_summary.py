import math

from .. import constraints
from ..enums import Precipitation, SkyCondition, Terrain
from ..exceptions import (
    DomainInvalidDecimalError,
    DomainMissingParameterError,
    DomainOutOfRangeError,
    DomainUnexpectedParameterError,
)


class RunningSummary:
    def __init__(
        self,
        *,
        terrain: Terrain,
        has_hills: bool | None = None,
        temperature_c: int | None = None,
        sky_condition: SkyCondition | None = None,
        precipitation: Precipitation | None = None,
        wind_speed_kmh: int | None = None,
        incline_pct: float | None = None,
        elevation_gain_m: int | None = None,
        elevation_loss_m: int | None = None,
        time_zone_1_s: int,
        time_zone_2_s: int,
        time_zone_3_s: int,
        time_zone_4_s: int,
        time_zone_5_s: int,
    ) -> None:
        self._terrain: Terrain = terrain
        self._has_hills: bool | None = has_hills
        self._temperature_c: int | None = temperature_c
        self._sky_condition: SkyCondition | None = sky_condition
        self._precipitation: Precipitation | None = precipitation
        self._wind_speed_kmh: int | None = wind_speed_kmh
        self._incline_pct: float | None = incline_pct
        self._elevation_gain_m: int | None = elevation_gain_m
        self._elevation_loss_m: int | None = elevation_loss_m
        self._time_zone_1_s: int = time_zone_1_s
        self._time_zone_2_s: int = time_zone_2_s
        self._time_zone_3_s: int = time_zone_3_s
        self._time_zone_4_s: int = time_zone_4_s
        self._time_zone_5_s: int = time_zone_5_s

        self._validate()

    @property
    def terrain(self) -> Terrain:
        return self._terrain

    @property
    def has_hills(self) -> bool | None:
        return self._has_hills

    @property
    def temperature_c(self) -> int | None:
        return self._temperature_c

    @property
    def sky_condition(self) -> SkyCondition | None:
        return self._sky_condition

    @property
    def precipitation(self) -> Precipitation | None:
        return self._precipitation

    @property
    def wind_speed_kmh(self) -> int | None:
        return self._wind_speed_kmh

    @property
    def incline_pct(self) -> float | None:
        return self._incline_pct

    @property
    def elevation_gain_m(self) -> int | None:
        return self._elevation_gain_m

    @property
    def elevation_loss_m(self) -> int | None:
        return self._elevation_loss_m

    @property
    def time_zone_1_s(self) -> int:
        return self._time_zone_1_s

    @property
    def time_zone_2_s(self) -> int:
        return self._time_zone_2_s

    @property
    def time_zone_3_s(self) -> int:
        return self._time_zone_3_s

    @property
    def time_zone_4_s(self) -> int:
        return self._time_zone_4_s

    @property
    def time_zone_5_s(self) -> int:
        return self._time_zone_5_s

    def update(
        self,
        *,
        has_hills: bool | None,
        temperature_c: int | None,
        sky_condition: SkyCondition | None,
        precipitation: Precipitation | None,
        wind_speed_kmh: int | None,
        incline_pct: float | None,
        elevation_gain_m: int | None,
        elevation_loss_m: int | None,
        time_zone_1_s: int,
        time_zone_2_s: int,
        time_zone_3_s: int,
        time_zone_4_s: int,
        time_zone_5_s: int,
    ) -> None:
        self._has_hills: bool | None = has_hills
        self._temperature_c: int | None = temperature_c
        self._sky_condition: SkyCondition | None = sky_condition
        self._precipitation: Precipitation | None = precipitation
        self._wind_speed_kmh: int | None = wind_speed_kmh
        self._incline_pct: float | None = incline_pct
        self._elevation_gain_m: int | None = elevation_gain_m
        self._elevation_loss_m: int | None = elevation_loss_m
        self._time_zone_1_s: int = time_zone_1_s
        self._time_zone_2_s: int = time_zone_2_s
        self._time_zone_3_s: int = time_zone_3_s
        self._time_zone_4_s: int = time_zone_4_s
        self._time_zone_5_s: int = time_zone_5_s

        self._validate()

    def _validate(self) -> None:
        # Check types
        if not isinstance(self._terrain, Terrain):
            raise TypeError(
                f"terrain must be an instance of Terrain, got {type(self._terrain).__name__}",
            )
        if self._has_hills is not None and not isinstance(self._has_hills, bool):
            raise TypeError(
                f"has_hills must be a bool or None, got {type(self._has_hills).__name__}",
            )
        if self._temperature_c is not None and type(self._temperature_c) is not int:
            raise TypeError(
                f"temperature_c must be a int or None, got {type(self._temperature_c).__name__}",
            )
        if self._sky_condition is not None and not isinstance(self._sky_condition, SkyCondition):
            raise TypeError(
                "sky_condition must be an instance of SkyCondition or None, "
                f"got {type(self._sky_condition).__name__}",
            )
        if self._precipitation is not None and not isinstance(self._precipitation, Precipitation):
            raise TypeError(
                "precipitation must be an instance of Precipitation or None, "
                f"got {type(self._precipitation).__name__}",
            )
        if self._wind_speed_kmh is not None and type(self._wind_speed_kmh) is not int:
            raise TypeError(
                f"wind_speed_kmh must be a int or None, got {type(self._wind_speed_kmh).__name__}",
            )
        if (
            self._incline_pct is not None
            and type(self._incline_pct) is not int
            and not isinstance(self._incline_pct, float)
        ):
            raise TypeError(
                "incline_pct must be a float, a int or None, "
                f"got {type(self._incline_pct).__name__}",
            )
        if self._elevation_gain_m is not None and type(self._elevation_gain_m) is not int:
            raise TypeError(
                "elevation_gain_m must be a int or None, "
                f"got {type(self._elevation_gain_m).__name__}",
            )
        if self._elevation_loss_m is not None and type(self._elevation_loss_m) is not int:
            raise TypeError(
                "elevation_loss_m must be a int or None, "
                f"got {type(self._elevation_loss_m).__name__}",
            )
        if type(self._time_zone_1_s) is not int:
            raise TypeError(
                f"time_zone_1_s must be a int, got {type(self._time_zone_1_s).__name__}",
            )
        if type(self._time_zone_2_s) is not int:
            raise TypeError(
                f"time_zone_2_s must be a int, got {type(self._time_zone_2_s).__name__}",
            )
        if type(self._time_zone_3_s) is not int:
            raise TypeError(
                f"time_zone_3_s must be a int, got {type(self._time_zone_3_s).__name__}",
            )
        if type(self._time_zone_4_s) is not int:
            raise TypeError(
                f"time_zone_4_s must be a int, got {type(self._time_zone_4_s).__name__}",
            )
        if type(self._time_zone_5_s) is not int:
            raise TypeError(
                f"time_zone_5_s must be a int, got {type(self._time_zone_5_s).__name__}",
            )

        # Check values
        if not (
            constraints.TIME_HR_ZONES_S_MIN
            <= self._time_zone_1_s
            <= constraints.TIME_HR_ZONES_S_MAX
        ):
            raise DomainOutOfRangeError(
                parameter_name="time_zone_1_s",
                accepted_range=(constraints.TIME_HR_ZONES_S_MIN, constraints.TIME_HR_ZONES_S_MAX),
                value=self._time_zone_1_s,
            )
        if not (
            constraints.TIME_HR_ZONES_S_MIN
            <= self._time_zone_2_s
            <= constraints.TIME_HR_ZONES_S_MAX
        ):
            raise DomainOutOfRangeError(
                parameter_name="time_zone_2_s",
                accepted_range=(constraints.TIME_HR_ZONES_S_MIN, constraints.TIME_HR_ZONES_S_MAX),
                value=self._time_zone_2_s,
            )
        if not (
            constraints.TIME_HR_ZONES_S_MIN
            <= self._time_zone_3_s
            <= constraints.TIME_HR_ZONES_S_MAX
        ):
            raise DomainOutOfRangeError(
                parameter_name="time_zone_3_s",
                accepted_range=(constraints.TIME_HR_ZONES_S_MIN, constraints.TIME_HR_ZONES_S_MAX),
                value=self._time_zone_3_s,
            )
        if not (
            constraints.TIME_HR_ZONES_S_MIN
            <= self._time_zone_4_s
            <= constraints.TIME_HR_ZONES_S_MAX
        ):
            raise DomainOutOfRangeError(
                parameter_name="time_zone_4_s",
                accepted_range=(constraints.TIME_HR_ZONES_S_MIN, constraints.TIME_HR_ZONES_S_MAX),
                value=self._time_zone_4_s,
            )
        if not (
            constraints.TIME_HR_ZONES_S_MIN
            <= self._time_zone_5_s
            <= constraints.TIME_HR_ZONES_S_MAX
        ):
            raise DomainOutOfRangeError(
                parameter_name="time_zone_5_s",
                accepted_range=(constraints.TIME_HR_ZONES_S_MIN, constraints.TIME_HR_ZONES_S_MAX),
                value=self._time_zone_5_s,
            )

        # Check values for outdoor terrain
        if self._terrain.is_outdoor:
            if self._has_hills is None:
                raise DomainMissingParameterError(parameter_name="has_hills")
            if self._temperature_c is None:
                raise DomainMissingParameterError(parameter_name="temperature_c")
            if not (
                constraints.TEMPERATURE_C_MIN
                <= self._temperature_c
                <= constraints.TEMPERATURE_C_MAX
            ):
                raise DomainOutOfRangeError(
                    parameter_name="temperature_c",
                    accepted_range=(constraints.TEMPERATURE_C_MIN, constraints.TEMPERATURE_C_MAX),
                    value=self._temperature_c,
                )
            if self._sky_condition is None:
                raise DomainMissingParameterError(parameter_name="sky_condition")
            if self._precipitation is None:
                raise DomainMissingParameterError(parameter_name="precipitation")
            if self._wind_speed_kmh is None:
                raise DomainMissingParameterError(parameter_name="wind_speed_kmh")
            if not (
                constraints.WIND_SPEED_KMH_MIN
                <= self._wind_speed_kmh
                <= constraints.WIND_SPEED_KMH_MAX
            ):
                raise DomainOutOfRangeError(
                parameter_name="wind_speed_kmh",
                accepted_range=(constraints.WIND_SPEED_KMH_MIN, constraints.WIND_SPEED_KMH_MAX),
                value=self._wind_speed_kmh,
            )
            if self._incline_pct is not None:
                raise DomainUnexpectedParameterError(parameter_name="incline_pct")
            if self._elevation_gain_m is None:
                raise DomainMissingParameterError(parameter_name="elevation_gain_m")
            if not (
                constraints.ELEVATION_M_MIN
                <= self._elevation_gain_m
                <= constraints.ELEVATION_M_MAX
            ):
                raise DomainOutOfRangeError(
                    parameter_name="elevation_gain_m",
                    accepted_range=(constraints.ELEVATION_M_MIN, constraints.ELEVATION_M_MAX),
                    value=self._elevation_gain_m,
                )
            if self._elevation_loss_m is None:
                raise DomainMissingParameterError(parameter_name="elevation_loss_m")
            if not (
                constraints.ELEVATION_M_MIN
                <= self._elevation_loss_m
                <= constraints.ELEVATION_M_MAX
            ):
                raise DomainOutOfRangeError(
                    parameter_name="elevation_loss_m",
                    accepted_range=(constraints.ELEVATION_M_MIN, constraints.ELEVATION_M_MAX),
                    value=self._elevation_loss_m,
                )
        # Check values for indoor terrain
        else:
            if self._has_hills is not None:
                raise DomainUnexpectedParameterError(parameter_name="has_hills")
            if self._temperature_c is not None:
                raise DomainUnexpectedParameterError(parameter_name="temperature_c")
            if self._sky_condition is not None:
                raise DomainUnexpectedParameterError(parameter_name="sky_condition")
            if self._precipitation is not None:
                raise DomainUnexpectedParameterError(parameter_name="precipitation")
            if self._wind_speed_kmh is not None:
                raise DomainUnexpectedParameterError(parameter_name="wind_speed_kmh")
            if self._incline_pct is None:
                raise DomainMissingParameterError(parameter_name="incline_pct")
            if not constraints.INCLINE_PCT_MIN <= self._incline_pct <= constraints.INCLINE_PCT_MAX:
                raise DomainOutOfRangeError(
                    parameter_name="incline_pct",
                    accepted_range=(constraints.INCLINE_PCT_MIN, constraints.INCLINE_PCT_MAX),
                    value=self._incline_pct,
                )
            if not (
                math.isfinite(self._incline_pct)
                and self._incline_pct == round(
                    self._incline_pct,
                    constraints.INCLINE_PCT_N_DECIMALS,
                )
            ):
                raise DomainInvalidDecimalError(
                    parameter_name="incline_pct",
                    n_accepted_decimals=constraints.INCLINE_PCT_N_DECIMALS,
                    value=self._incline_pct,
                )
            if self._elevation_gain_m is not None:
                raise DomainUnexpectedParameterError(parameter_name="elevation_gain_m")
            if self._elevation_loss_m is not None:
                raise DomainUnexpectedParameterError(parameter_name="elevation_loss_m")

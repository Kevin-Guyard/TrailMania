from ..enums import Precipitation, SkyCondition, Terrain


class RunningSummary:
    def __init__(
        self,
        *,
        terrain: Terrain,
        has_hills: bool,
        temperature_c: int,
        sky_condition: SkyCondition,
        precipitation: Precipitation,
        wind_speed_kmh: int,
        incline_pct: float | None = None,
        elevation_gain_m: int | None = None,
        elevation_loss_m: int | None = None,
    ) -> None:
        self._terrain: Terrain = terrain
        self._has_hills: bool = has_hills
        self._temperature_c: int = temperature_c
        self._sky_condition: SkyCondition = sky_condition
        self._precipitation: Precipitation = precipitation
        self._wind_speed_kmh: int = wind_speed_kmh
        self._incline_pct: float | None = incline_pct
        self._elevation_gain_m: int |None = elevation_gain_m
        self._elevation_loss_m: int | None = elevation_loss_m
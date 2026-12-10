from dataclasses import dataclass

from ...domain.enums import Precipitation, SkyCondition, Terrain


@dataclass(frozen=True, kw_only=True)
class CreateRunningSummaryRequest:
    terrain: Terrain
    has_hills: bool | None = None
    temperature_c: int | None = None
    sky_condition: SkyCondition | None = None
    precipitation: Precipitation | None = None
    wind_speed_kmh: int | None = None
    incline_pct: float | None = None
    elevation_gain_m: int | None = None
    elevation_loss_m: int | None = None
    time_zone_1_s: int | None = None
    time_zone_2_s: int | None = None
    time_zone_3_s: int | None = None
    time_zone_4_s: int | None = None
    time_zone_5_s: int | None = None
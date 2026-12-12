from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Enum,
    ForeignKey,
    Integer,
    Numeric,
    SmallInteger,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ....domain.enums import Precipitation, SkyCondition, Terrain
from .. import Base

if TYPE_CHECKING:
    from .workout_db_model import WorkoutDbModel


class RunningSummaryDbModel(Base):
    __tablename__: str = "running_summary"

    workout_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("workout.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    terrain: Mapped[Terrain] = mapped_column(
        Enum(Terrain, name="terrain", create_constraint=True),
        nullable=False,
    )
    has_hills: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    temperature_c: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    sky_condition: Mapped[SkyCondition | None] = mapped_column(
        Enum(SkyCondition, name="sky_condition", create_constraint=True),
        nullable=True,
    )
    precipitation: Mapped[Precipitation | None] = mapped_column(
        Enum(Precipitation, name="precipitation", create_constraint=True),
        nullable=True,
    )
    wind_speed_kmh: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    incline_pct: Mapped[Decimal | None] = mapped_column(Numeric(3, 1), nullable=True)
    elevation_gain_m: Mapped[int | None] = mapped_column(Integer, nullable=True)
    elevation_loss_m: Mapped[int | None] = mapped_column(Integer, nullable=True)
    time_zone_1_s: Mapped[int] = mapped_column(Integer, nullable=False)
    time_zone_2_s: Mapped[int] = mapped_column(Integer, nullable=False)
    time_zone_3_s: Mapped[int] = mapped_column(Integer, nullable=False)
    time_zone_4_s: Mapped[int] = mapped_column(Integer, nullable=False)
    time_zone_5_s: Mapped[int] = mapped_column(Integer, nullable=False)

    workout: Mapped[WorkoutDbModel] = relationship(back_populates="running_summary")

from typing import TYPE_CHECKING

from sqlalchemy import (
    Enum,
    ForeignKey,
    Integer,
    SmallInteger,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ....domain.enums import MovementType, SegmentRole
from .. import Base

if TYPE_CHECKING:
    from .workout_db_model import WorkoutDbModel


class RunningSegmentDbModel(Base):
    __tablename__ = "running_segment"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    workout_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("workout.id", ondelete="CASCADE"),
        nullable=False,
    )
    position: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    segment_role: Mapped[SegmentRole] = mapped_column(
        Enum(SegmentRole, name="segment_role", create_constraint=True),
        nullable=False,
    )
    movement_type: Mapped[MovementType] = mapped_column(
        Enum(MovementType, name="movement_type", create_constraint=True),
        nullable=False,
    )
    duration_s: Mapped[int] = mapped_column(Integer, nullable=False)
    distance_m: Mapped[int] = mapped_column(Integer, nullable=False)
    average_hr_bpm: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    maximum_hr_bpm: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)

    workout: Mapped[WorkoutDbModel] = relationship(back_populates="running_segments")

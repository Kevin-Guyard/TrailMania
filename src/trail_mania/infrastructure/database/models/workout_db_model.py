from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, Integer, SmallInteger, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ....domain.enums import WorkoutType
from .. import Base

if TYPE_CHECKING:
    from .running_segment_db_model import RunningSegmentDbModel
    from .running_summary_db_model import RunningSummaryDbModel


class WorkoutDbModel(Base):
    __tablename__: str = "workout"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    workout_type: Mapped[WorkoutType] = mapped_column(
        Enum(WorkoutType, name="workout_type", create_constraint=True),
        nullable=False,
    )
    performed_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    rpe: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    comments: Mapped[str] = mapped_column(Text, nullable=False)

    running_summary: Mapped[RunningSummaryDbModel | None] = relationship(
        back_populates="workout",
        uselist=False,
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    running_segments: Mapped[list[RunningSegmentDbModel]] = relationship(
        back_populates="workout",
        order_by="RunningSegmentDbModel.position",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

from collections.abc import Callable
from types import TracebackType
from typing import Self

from sqlalchemy.exc import DataError, IntegrityError, OperationalError
from sqlalchemy.orm import Session

from ..exceptions import PersistenceError
from .workout_repository import SqlAlchemyWorkoutRepository


class SqlAlchemyUnitOfWork:
    def __init__(self, session_factory: Callable[[], Session]) -> None:
        self._session_factory = session_factory
        self._session: Session | None = None
        self._workouts: SqlAlchemyWorkoutRepository | None = None

    @property
    def workouts(self) -> SqlAlchemyWorkoutRepository:
        if self._workouts is None:
            raise RuntimeError("No uncommitted unit of work is active.")
        return self._workouts

    def __enter__(self) -> Self:
        if self._session is not None:
            raise RuntimeError("The unit of work is already active.")

        session = self._session_factory()
        self._session = session

        try:
            self._workouts = SqlAlchemyWorkoutRepository(session)
        except BaseException as error:
            self._close(error)
            raise
        return self

    def commit(self) -> None:
        if self._session is None or self._workouts is None:
            raise RuntimeError("No uncommitted unit of work is active.")

        try:
            self._session.commit()
        except (DataError, IntegrityError, OperationalError) as error:
            raise PersistenceError("Could not commit the transaction.") from error

        self._workouts = None

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self._close(exc_value)

    def _close(self, original_error: BaseException | None) -> None:
        session = self._session
        self._session = None
        self._workouts = None

        if session is not None:
            session.close()

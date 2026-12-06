import sqlite3
from pathlib import Path

from sqlalchemy import URL, Engine, create_engine, event
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import ConnectionPoolEntry

from .base import Base


def _enable_foreign_keys(
    connection: sqlite3.Connection,
    _connection_record: ConnectionPoolEntry,
) -> None:
    # Enable foreign keys outside a transaction on each new connection.
    previous_autocommit: int = connection.autocommit
    connection.autocommit = True
    try:
        cursor: sqlite3.Cursor = connection.execute("PRAGMA foreign_keys=ON")
        cursor.close()
    finally:
        connection.autocommit = previous_autocommit


class Database:
    def __init__(self, path: str | Path) -> None:
        self.path: Path = Path(path).expanduser().resolve()
        self.engine: Engine = create_engine(
            URL.create("sqlite+pysqlite", database=str(self.path)),
            connect_args={"autocommit": False},
        )
        event.listen(self.engine, "connect", _enable_foreign_keys)
        self._session_factory: sessionmaker[Session] = sessionmaker(
            bind=self.engine,
            expire_on_commit=False,
        )

    def initialize(self) -> None:
        from . import models  # noqa: F401 -- Register ORM tables.

        self.path.parent.mkdir(parents=True, exist_ok=True)
        Base.metadata.create_all(self.engine)

    def create_session(self) -> Session:
        return self._session_factory()

    def dispose(self) -> None:
        self.engine.dispose()

import os
from pathlib import Path

import flet as ft

from .infrastructure.database import Database


def main_app(page: ft.Page) -> None:
    page.title = "Trail Mania"

    # Initialize database
    storage_directory: Path = Path(
        os.environ.get("FLET_APP_STORAGE_DATA") or ".flet/storage/data",
    )
    database: Database = Database(storage_directory / "trail_mania.sqlite3")
    database.initialize()

    page.on_close = lambda _: database.dispose()

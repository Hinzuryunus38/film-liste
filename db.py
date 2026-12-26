import sqlite3
from pathlib import Path

from flask import Flask, current_app, g


def normalize(value: str | None) -> str | None:
    """Normalize text for case-insensitive Turkish-aware SQLite searches."""
    if value is None:
        return None
    return value.replace("İ", "i").replace("ı", "i").casefold()


def get_db() -> sqlite3.Connection:
    """Return the connection associated with the current application context."""
    if "db" not in g:
        connection = sqlite3.connect(current_app.config["DATABASE"])
        try:
            connection.row_factory = sqlite3.Row
            connection.create_function("normalize", 1, normalize)
        except Exception:
            connection.close()
            raise
        g.db = connection
    return g.db


def close_db(_error: BaseException | None = None) -> None:
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def init_db() -> None:
    """Create the schema if needed without removing existing records."""
    schema_path = Path(__file__).with_name("schema.sql")
    with schema_path.open("r", encoding="utf-8") as schema_file:
        get_db().executescript(schema_file.read())


def init_app(app: Flask) -> None:
    app.teardown_appcontext(close_db)

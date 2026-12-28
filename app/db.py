import sqlite3
from contextlib import closing
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = PROJECT_ROOT / "data" / "consentlock.db"
INITIAL_MIGRATION = PROJECT_ROOT / "migrations" / "001_initial.sql"


def connect() -> sqlite3.Connection:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize() -> None:
    sql = INITIAL_MIGRATION.read_text(encoding="utf-8")
    with closing(connect()) as connection:
        connection.executescript(sql)


if __name__ == "__main__":
    initialize()
    print(f"Database ready at {DATABASE_PATH}")
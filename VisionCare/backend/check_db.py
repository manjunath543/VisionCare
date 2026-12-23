"""Check that VisionCare can connect to PostgreSQL. Does not start the AI model."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sqlalchemy.exc import SQLAlchemyError

from app.database import Base, check_connection, engine, ensure_schema
from app.models import (  # noqa: F401
    Appointment,
    Notification,
    Patient,
    Prediction,
    Report,
    RetinaScan,
    User,
)


def main() -> int:
    try:
        check_connection()
        ensure_schema()
        check_connection()
    except SQLAlchemyError as exc:
        print("Database connection FAILED.")
        print(exc)
        return 1

    print("Database connection successful.")
    print("Tables created (if they did not already exist):")
    for table in Base.metadata.sorted_tables:
        print(f"  - {table.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

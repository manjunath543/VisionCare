from collections.abc import Generator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import get_settings

settings = get_settings()

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def ensure_schema() -> None:
    Base.metadata.create_all(bind=engine)
    statements = [
        "CREATE UNIQUE INDEX IF NOT EXISTS uq_patients_user_id ON patients (user_id)",
        "ALTER TABLE patients ADD COLUMN IF NOT EXISTS gender VARCHAR(20)",
        "ALTER TABLE patients ADD COLUMN IF NOT EXISTS phone VARCHAR(50)",
        "ALTER TABLE patients ADD COLUMN IF NOT EXISTS email VARCHAR(255)",
        "ALTER TABLE patients ADD COLUMN IF NOT EXISTS patient_code VARCHAR(50)",
        """
        UPDATE patients
        SET patient_code = 'VC-' || LPAD(id::text, 4, '0')
        WHERE patient_code IS NULL
        """,
        """
        UPDATE patients p
        SET email = u.email
        FROM users u
        WHERE p.user_id = u.id AND p.email IS NULL
        """,
        "UPDATE patients SET gender = sex WHERE gender IS NULL AND sex IS NOT NULL",
        "CREATE UNIQUE INDEX IF NOT EXISTS uq_patients_patient_code ON patients (patient_code)",
        "ALTER TABLE retina_scans ADD COLUMN IF NOT EXISTS status VARCHAR(50) DEFAULT 'uploaded'",
        "UPDATE retina_scans SET status = 'uploaded' WHERE status IS NULL",
        "ALTER TABLE reports ADD COLUMN IF NOT EXISTS file_path VARCHAR(1024)",
        "ALTER TABLE notifications ADD COLUMN IF NOT EXISTS notification_type VARCHAR(50) DEFAULT 'general'",
        "ALTER TABLE notifications ADD COLUMN IF NOT EXISTS report_id INTEGER",
        "ALTER TABLE appointments ADD COLUMN IF NOT EXISTS doctor_name VARCHAR(255)",
        "ALTER TABLE appointments ADD COLUMN IF NOT EXISTS reason TEXT",
        """
        UPDATE appointments
        SET reason = notes
        WHERE reason IS NULL AND notes IS NOT NULL
        """,
        """
        UPDATE appointments SET status = 'Scheduled'
        WHERE lower(status) IN ('scheduled', 'pending', 'booked', 'confirmed')
        """,
        """
        UPDATE appointments SET status = 'Completed'
        WHERE lower(status) IN ('completed', 'done', 'finished')
        """,
        """
        UPDATE appointments SET status = 'Cancelled'
        WHERE lower(status) IN ('cancelled', 'canceled')
        """,
        """
        CREATE TABLE IF NOT EXISTS device_tokens (
            id SERIAL PRIMARY KEY,
            patient_id INTEGER NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
            token VARCHAR(512) NOT NULL UNIQUE,
            platform VARCHAR(20) NOT NULL DEFAULT 'android',
            created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
        )
        """,
        "CREATE INDEX IF NOT EXISTS ix_device_tokens_patient_id ON device_tokens (patient_id)",
        "CREATE UNIQUE INDEX IF NOT EXISTS uq_device_tokens_token ON device_tokens (token)",
    ]
    with engine.begin() as connection:
        for statement in statements:
            connection.execute(text(statement))


def check_connection() -> None:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

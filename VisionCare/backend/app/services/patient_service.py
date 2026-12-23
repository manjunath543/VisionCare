from __future__ import annotations

import secrets

from sqlalchemy.orm import Session

from app.models import Patient, User


def assign_patient_code(db: Session, patient: Patient, requested: str | None = None) -> None:
    if requested:
        code = requested.strip().upper()
        clash = (
            db.query(Patient)
            .filter(Patient.patient_code == code, Patient.id != patient.id)
            .one_or_none()
        )
        if clash is not None:
            raise ValueError("patient_id is already in use")
        patient.patient_code = code
        return

    if patient.patient_code:
        return

    patient.patient_code = f"VC-{patient.id:04d}"
    db.flush()


def patient_to_dict(patient: Patient) -> dict:
    return {
        "id": patient.id,
        "patient_id": patient.patient_code or f"VC-{patient.id:04d}",
        "name": patient.full_name,
        "age": patient.age,
        "gender": patient.gender or patient.sex,
        "phone": patient.phone,
        "email": patient.email,
        "user_id": patient.user_id,
    }


def generate_temporary_password() -> str:
    return secrets.token_urlsafe(12)


def find_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email.lower()).one_or_none()

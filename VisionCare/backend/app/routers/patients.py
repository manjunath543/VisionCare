from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.deps import get_current_patient_profile, require_admin
from app.core.roles import PATIENT
from app.core.security import hash_password
from app.database import get_db
from app.models import Appointment, DeviceToken, Notification, Patient, User
from app.routers.reports import ReportOut, list_reports_for_patient
from app.schemas.patients import PatientCreate, PatientCreated, PatientOut, PatientUpdate
from app.services.patient_service import (
    assign_patient_code,
    find_user_by_email,
    generate_temporary_password,
    patient_to_dict,
)

router = APIRouter(prefix="/api/patients", tags=["patients"])


class DeviceTokenRequest(BaseModel):
    token: str = Field(min_length=10, max_length=512)
    platform: str = Field(default="android", max_length=20)


def _notification_dict(item: Notification, patient: Patient) -> dict:
    return {
        "id": item.id,
        "patient_id": patient.patient_code or str(patient.id),
        "patient_numeric_id": patient.id,
        "patient_name": patient.full_name,
        "title": item.title,
        "message": item.message,
        "is_read": item.is_read,
        "notification_type": item.notification_type or "general",
        "report_id": item.report_id,
        "created_at": item.created_at,
    }

@router.post("", response_model=PatientCreated, status_code=status.HTTP_201_CREATED)
def create_patient(
    body: PatientCreate,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    email = str(body.email).lower()
    existing_user = find_user_by_email(db, email)
    temporary_password = None

    if existing_user is not None:
        if existing_user.role != PATIENT:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email belongs to a non-patient account",
            )
        linked = db.query(Patient).filter(Patient.user_id == existing_user.id).one_or_none()
        if linked is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="This email is already connected to a patient",
            )
        user = existing_user
        user.full_name = body.name.strip()
    else:
        temporary_password = body.password or generate_temporary_password()
        user = User(
            email=email,
            hashed_password=hash_password(temporary_password),
            full_name=body.name.strip(),
            role=PATIENT,
            is_active=True,
        )
        db.add(user)
        db.flush()

    patient = Patient(
        user_id=user.id,
        full_name=body.name.strip(),
        age=body.age,
        sex=body.gender.strip(),
        gender=body.gender.strip(),
        phone=body.phone.strip(),
        email=email,
    )
    db.add(patient)
    db.flush()

    try:
        assign_patient_code(db, patient, body.patient_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc

    db.commit()
    db.refresh(patient)
    payload = patient_to_dict(patient)
    payload["temporary_password"] = None if body.password else temporary_password
    return payload


@router.get("", response_model=list[PatientOut])
def list_patients(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    patients = db.query(Patient).order_by(Patient.id.asc()).all()
    return [patient_to_dict(item) for item in patients]


@router.get("/me", response_model=PatientOut)
def read_own_patient_profile(patient: Patient = Depends(get_current_patient_profile)):
    return patient_to_dict(patient)


@router.get("/me/reports", response_model=list[ReportOut])
def read_own_reports(
    patient: Patient = Depends(get_current_patient_profile),
    db: Session = Depends(get_db),
):
    return list_reports_for_patient(db, patient)


@router.get("/me/appointments")
def read_own_appointments(
    patient: Patient = Depends(get_current_patient_profile),
    db: Session = Depends(get_db),
):
    items = (
        db.query(Appointment)
        .filter(Appointment.patient_id == patient.id)
        .order_by(Appointment.scheduled_at.desc())
        .all()
    )
    return [
        {
            "id": item.id,
            "patient_id": patient.patient_code or str(patient.id),
            "patient_numeric_id": patient.id,
            "patient_name": patient.full_name,
            "doctor_name": item.doctor_name or "",
            "scheduled_at": item.scheduled_at,
            "appointment_date": item.scheduled_at.date().isoformat() if item.scheduled_at else None,
            "appointment_time": item.scheduled_at.strftime("%H:%M") if item.scheduled_at else None,
            "reason": item.reason or item.notes,
            "notes": item.notes,
            "status": item.status,
            "created_at": item.created_at,
        }
        for item in items
    ]


@router.get("/me/notifications")
def read_own_notifications(
    patient: Patient = Depends(get_current_patient_profile),
    db: Session = Depends(get_db),
):
    items = (
        db.query(Notification)
        .filter(Notification.patient_id == patient.id)
        .order_by(Notification.id.desc())
        .all()
    )
    return [_notification_dict(item, patient) for item in items]


@router.post("/me/device-token", status_code=status.HTTP_201_CREATED)
def register_device_token(
    body: DeviceTokenRequest,
    patient: Patient = Depends(get_current_patient_profile),
    db: Session = Depends(get_db),
):
    token = body.token.strip()
    platform = (body.platform or "android").strip().lower()
    existing = db.query(DeviceToken).filter(DeviceToken.token == token).one_or_none()
    if existing is not None:
        existing.patient_id = patient.id
        existing.platform = platform
        db.commit()
        db.refresh(existing)
        return {
            "id": existing.id,
            "patient_id": patient.id,
            "platform": existing.platform,
            "status": "updated",
        }

    item = DeviceToken(patient_id=patient.id, token=token, platform=platform)
    db.add(item)
    db.commit()
    db.refresh(item)
    return {
        "id": item.id,
        "patient_id": patient.id,
        "platform": item.platform,
        "status": "registered",
    }


@router.delete("/me/device-token")
def unregister_device_token(
    body: DeviceTokenRequest,
    patient: Patient = Depends(get_current_patient_profile),
    db: Session = Depends(get_db),
):
    token = body.token.strip()
    item = (
        db.query(DeviceToken)
        .filter(DeviceToken.token == token, DeviceToken.patient_id == patient.id)
        .one_or_none()
    )
    if item is None:
        raise HTTPException(status_code=404, detail="Device token not found")
    db.delete(item)
    db.commit()
    return {"status": "removed"}


@router.put("/me/notifications/{notification_id}/read")
def mark_own_notification_read(
    notification_id: int,
    patient: Patient = Depends(get_current_patient_profile),
    db: Session = Depends(get_db),
):
    item = db.get(Notification, notification_id)
    if item is None or item.patient_id != patient.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notification not found")
    item.is_read = True
    db.commit()
    db.refresh(item)
    return _notification_dict(item, patient)


@router.get("/{id}", response_model=PatientOut)
def read_patient(
    id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    patient = db.get(Patient, id)
    if patient is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")
    return patient_to_dict(patient)


@router.put("/{id}", response_model=PatientOut)
def update_patient(
    id: int,
    body: PatientUpdate,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    patient = db.get(Patient, id)
    if patient is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")

    user = db.get(User, patient.user_id)
    if body.name is not None:
        patient.full_name = body.name.strip()
        if user is not None:
            user.full_name = patient.full_name
    if body.age is not None:
        patient.age = body.age
    if body.gender is not None:
        patient.gender = body.gender.strip()
        patient.sex = patient.gender
    if body.phone is not None:
        patient.phone = body.phone.strip()
    if body.email is not None:
        email = str(body.email).lower()
        other_user = find_user_by_email(db, email)
        if other_user is not None and other_user.id != patient.user_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email is already registered to another account",
            )
        patient.email = email
        if user is not None:
            user.email = email
    if body.patient_id is not None:
        try:
            assign_patient_code(db, patient, body.patient_id)
        except ValueError as exc:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc

    db.commit()
    db.refresh(patient)
    return patient_to_dict(patient)


@router.delete("/{id}")
def delete_patient(
    id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    patient = db.get(Patient, id)
    if patient is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")

    user = db.get(User, patient.user_id)
    db.delete(patient)
    db.flush()
    if user is not None and user.role == PATIENT:
        db.delete(user)
    db.commit()
    return {"status": "deleted", "id": id}

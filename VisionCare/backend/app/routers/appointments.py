from datetime import date, datetime, time

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.deps import require_admin
from app.database import get_db
from app.models import Appointment, Patient, User

router = APIRouter(prefix="/api/appointments", tags=["appointments"])

ALLOWED_STATUSES = {"Scheduled", "Completed", "Cancelled"}


class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_name: str = Field(min_length=1, max_length=255)
    scheduled_at: datetime | None = None
    appointment_date: date | None = None
    appointment_time: str | None = Field(default=None, description="HH:MM or HH:MM:SS")
    reason: str | None = None
    notes: str | None = None
    status: str = "Scheduled"


class AppointmentUpdate(BaseModel):
    doctor_name: str | None = Field(default=None, max_length=255)
    scheduled_at: datetime | None = None
    appointment_date: date | None = None
    appointment_time: str | None = None
    reason: str | None = None
    notes: str | None = None
    status: str | None = Field(default=None, max_length=50)


def _normalize_status(raw: str | None, *, default: str = "Scheduled") -> str:
    if not raw:
        return default
    value = raw.strip()
    for allowed in ALLOWED_STATUSES:
        if value.lower() == allowed.lower():
            return allowed
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=f"Status must be one of: {', '.join(sorted(ALLOWED_STATUSES))}",
    )


def _combine_datetime(
    *,
    scheduled_at: datetime | None,
    appointment_date: date | None,
    appointment_time: str | None,
    existing: datetime | None = None,
) -> datetime:
    if scheduled_at is not None:
        return scheduled_at

    if appointment_date is not None:
        parsed_time = time(9, 0)
        if appointment_time:
            parts = appointment_time.strip().split(":")
            try:
                hour = int(parts[0])
                minute = int(parts[1]) if len(parts) > 1 else 0
                second = int(parts[2]) if len(parts) > 2 else 0
                parsed_time = time(hour, minute, second)
            except (ValueError, IndexError) as exc:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="appointment_time must be HH:MM",
                ) from exc
        return datetime.combine(appointment_date, parsed_time)

    if existing is not None:
        return existing

    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Provide scheduled_at or appointment_date (+ optional appointment_time)",
    )


def _status_for_response(raw: str | None) -> str:
    if not raw:
        return "Scheduled"
    value = raw.strip()
    for allowed in ALLOWED_STATUSES:
        if value.lower() == allowed.lower():
            return allowed
    low = value.lower()
    if low in {"scheduled", "pending", "booked", "confirmed"}:
        return "Scheduled"
    if low in {"completed", "done", "finished"}:
        return "Completed"
    if low in {"cancelled", "canceled"}:
        return "Cancelled"
    return value


def _to_dict(item: Appointment, patient: Patient | None) -> dict:
    when = item.scheduled_at
    reason = item.reason or item.notes
    return {
        "id": item.id,
        "patient_id": patient.patient_code if patient else str(item.patient_id),
        "patient_numeric_id": item.patient_id,
        "patient_name": patient.full_name if patient else None,
        "doctor_name": item.doctor_name or "",
        "scheduled_at": when,
        "appointment_date": when.date().isoformat() if when else None,
        "appointment_time": when.strftime("%H:%M") if when else None,
        "reason": reason,
        "notes": item.notes,
        "status": _status_for_response(item.status),
        "created_at": item.created_at,
    }


@router.post("", status_code=status.HTTP_201_CREATED)
def create_appointment(
    body: AppointmentCreate,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    patient = db.get(Patient, body.patient_id)
    if patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")

    when = _combine_datetime(
        scheduled_at=body.scheduled_at,
        appointment_date=body.appointment_date,
        appointment_time=body.appointment_time,
    )
    reason = (body.reason or body.notes or "").strip() or None
    item = Appointment(
        patient_id=patient.id,
        doctor_name=body.doctor_name.strip(),
        scheduled_at=when,
        reason=reason,
        notes=body.notes or reason,
        status=_normalize_status(body.status),
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return _to_dict(item, patient)


@router.get("")
def list_appointments(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    items = db.query(Appointment).order_by(Appointment.scheduled_at.desc()).all()
    out = []
    for item in items:
        patient = db.get(Patient, item.patient_id)
        out.append(_to_dict(item, patient))
    return out


@router.get("/{id}")
def get_appointment(
    id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    item = db.get(Appointment, id)
    if item is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    patient = db.get(Patient, item.patient_id)
    return _to_dict(item, patient)


@router.put("/{id}")
def update_appointment(
    id: int,
    body: AppointmentUpdate,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    item = db.get(Appointment, id)
    if item is None:
        raise HTTPException(status_code=404, detail="Appointment not found")

    if body.doctor_name is not None:
        name = body.doctor_name.strip()
        if not name:
            raise HTTPException(status_code=400, detail="doctor_name cannot be empty")
        item.doctor_name = name

    if (
        body.scheduled_at is not None
        or body.appointment_date is not None
        or body.appointment_time is not None
    ):
        item.scheduled_at = _combine_datetime(
            scheduled_at=body.scheduled_at,
            appointment_date=body.appointment_date,
            appointment_time=body.appointment_time,
            existing=item.scheduled_at,
        )

    if body.reason is not None:
        item.reason = body.reason.strip() or None
        if body.notes is None:
            item.notes = item.reason
    if body.notes is not None:
        item.notes = body.notes
        if body.reason is None and not item.reason:
            item.reason = body.notes
    if body.status is not None:
        item.status = _normalize_status(body.status)

    db.commit()
    db.refresh(item)
    patient = db.get(Patient, item.patient_id)
    return _to_dict(item, patient)


@router.post("/{id}/cancel")
def cancel_appointment(
    id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    item = db.get(Appointment, id)
    if item is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    item.status = "Cancelled"
    db.commit()
    db.refresh(item)
    patient = db.get(Patient, item.patient_id)
    return _to_dict(item, patient)

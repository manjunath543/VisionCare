from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.deps import get_current_patient_profile, require_admin
from app.database import get_db
from app.models import Notification, Patient, User
from app.services.fcm_service import (
    REPORT_READY_BODY,
    REPORT_READY_TITLE,
    notify_report_ready,
    send_fcm_to_patient,
    create_in_app_notification,
)

router = APIRouter(prefix="/api/notifications", tags=["notifications"])


class NotificationCreate(BaseModel):
    patient_id: int
    title: str = Field(min_length=1, max_length=255)
    message: str = Field(min_length=1)
    send_push: bool = True


class TestPushRequest(BaseModel):
    """Admin can force a report-ready style push for testing."""
    patient_id: int
    report_id: int | None = None


def _to_dict(item: Notification, patient: Patient | None) -> dict:
    return {
        "id": item.id,
        "patient_id": patient.patient_code if patient else str(item.patient_id),
        "patient_numeric_id": item.patient_id,
        "patient_name": patient.full_name if patient else None,
        "title": item.title,
        "message": item.message,
        "is_read": item.is_read,
        "notification_type": item.notification_type or "general",
        "report_id": item.report_id,
        "created_at": item.created_at,
    }


@router.post("", status_code=status.HTTP_201_CREATED)
def create_notification(
    body: NotificationCreate,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    patient = db.get(Patient, body.patient_id)
    if patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    item = create_in_app_notification(
        db,
        patient=patient,
        title=body.title.strip(),
        message=body.message.strip(),
        notification_type="general",
    )
    push_result = None
    if body.send_push:
        push_result = send_fcm_to_patient(
            db,
            patient=patient,
            title=item.title,
            body=item.message,
            data={"type": "general", "notification_id": str(item.id)},
        )
    db.commit()
    db.refresh(item)
    payload = _to_dict(item, patient)
    payload["push"] = push_result
    return payload


@router.post("/test-report-ready", status_code=status.HTTP_201_CREATED)
def test_report_ready_push(
    body: TestPushRequest,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    """End-to-end test helper: same title/body as real report-ready push (no PHI)."""
    patient = db.get(Patient, body.patient_id)
    if patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    result = notify_report_ready(
        db,
        patient=patient,
        report_id=body.report_id,
    )
    return {
        "title": REPORT_READY_TITLE,
        "message": REPORT_READY_BODY,
        "patient_id": patient.id,
        "push": result,
    }


@router.get("")
def list_notifications(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    items = db.query(Notification).order_by(Notification.id.desc()).all()
    out = []
    for item in items:
        patient = db.get(Patient, item.patient_id)
        out.append(_to_dict(item, patient))
    return out


@router.put("/{id}/read")
def mark_read(
    id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    item = db.get(Notification, id)
    if item is None:
        raise HTTPException(status_code=404, detail="Notification not found")
    item.is_read = True
    db.commit()
    db.refresh(item)
    patient = db.get(Patient, item.patient_id)
    return _to_dict(item, patient)


@router.post("/me/test-push")
def patient_self_test_push(
    patient: Patient = Depends(get_current_patient_profile),
    db: Session = Depends(get_db),
):
    """Patient can trigger a safe test push to their own registered devices."""
    create_in_app_notification(
        db,
        patient=patient,
        title=REPORT_READY_TITLE,
        message=REPORT_READY_BODY,
        notification_type="report_ready",
    )
    result = send_fcm_to_patient(
        db,
        patient=patient,
        title=REPORT_READY_TITLE,
        body=REPORT_READY_BODY,
        data={"type": "report_ready", "report_id": "0"},
    )
    db.commit()
    return {"push": result}

"""Firebase Cloud Messaging helpers for VisionCare patient push alerts."""

from __future__ import annotations

import logging
from pathlib import Path

from sqlalchemy.orm import Session

from app.config import get_settings
from app.models import DeviceToken, Notification, Patient

logger = logging.getLogger(__name__)

REPORT_READY_TITLE = "VisionCare Report Ready"
REPORT_READY_BODY = (
    "Your retinal screening report is ready. Open the VisionCare app to view it."
)

_firebase_ready = False
_firebase_init_attempted = False


def _init_firebase() -> bool:
    global _firebase_ready, _firebase_init_attempted
    if _firebase_init_attempted:
        return _firebase_ready
    _firebase_init_attempted = True

    settings = get_settings()
    if not settings.fcm_enabled:
        logger.info("FCM disabled via FCM_ENABLED=false")
        return False

    cred_path = settings.firebase_credentials_path
    if not cred_path:
        logger.warning(
            "FIREBASE_CREDENTIALS_PATH not set — push notifications will be skipped "
            "(in-app notification rows are still saved)."
        )
        return False

    path = Path(cred_path)
    if not path.is_file():
        logger.warning("Firebase credentials file not found: %s", path)
        return False

    try:
        import firebase_admin
        from firebase_admin import credentials

        if not firebase_admin._apps:
            firebase_admin.initialize_app(credentials.Certificate(str(path)))
        _firebase_ready = True
        logger.info("Firebase Admin initialized for FCM")
    except Exception as exc:  # noqa: BLE001
        logger.exception("Failed to initialize Firebase Admin: %s", exc)
        _firebase_ready = False
    return _firebase_ready


def create_in_app_notification(
    db: Session,
    *,
    patient: Patient,
    title: str,
    message: str,
    notification_type: str = "general",
    report_id: int | None = None,
) -> Notification:
    item = Notification(
        patient_id=patient.id,
        title=title,
        message=message,
        is_read=False,
        notification_type=notification_type,
        report_id=report_id,
    )
    db.add(item)
    db.flush()
    return item


def send_fcm_to_patient(
    db: Session,
    *,
    patient: Patient,
    title: str,
    body: str,
    data: dict[str, str] | None = None,
) -> dict:
    """Send FCM to all registered device tokens for a patient.

    Returns a summary dict. Never raises — report generation must not fail on push errors.
    """
    tokens = (
        db.query(DeviceToken)
        .filter(DeviceToken.patient_id == patient.id)
        .order_by(DeviceToken.id.desc())
        .all()
    )
    if not tokens:
        return {"sent": 0, "failed": 0, "skipped": "no_device_tokens"}

    if not _init_firebase():
        return {"sent": 0, "failed": 0, "skipped": "firebase_not_configured"}

    from firebase_admin import messaging

    payload_data = {k: str(v) for k, v in (data or {}).items()}
    sent = 0
    failed = 0
    stale: list[DeviceToken] = []

    for device in tokens:
        message = messaging.Message(
            token=device.token,
            notification=messaging.Notification(title=title, body=body),
            data=payload_data,
            android=messaging.AndroidConfig(
                priority="high",
                notification=messaging.AndroidNotification(
                    channel_id="visioncare_reports",
                    click_action="FLUTTER_NOTIFICATION_CLICK",
                ),
            ),
        )
        try:
            messaging.send(message)
            sent += 1
        except Exception as exc:  # noqa: BLE001
            failed += 1
            err = str(exc).lower()
            logger.warning("FCM send failed for patient %s: %s", patient.id, exc)
            if "not-found" in err or "unregistered" in err or "invalid" in err:
                stale.append(device)

    for device in stale:
        db.delete(device)

    return {"sent": sent, "failed": failed, "skipped": None}


def notify_report_ready(db: Session, *, patient: Patient, report_id: int | None) -> dict:
    """Persist in-app notification and attempt FCM push (no PHI in push text)."""
    linked_report_id = report_id if report_id and report_id > 0 else None
    create_in_app_notification(
        db,
        patient=patient,
        title=REPORT_READY_TITLE,
        message=REPORT_READY_BODY,
        notification_type="report_ready",
        report_id=linked_report_id,
    )
    result = send_fcm_to_patient(
        db,
        patient=patient,
        title=REPORT_READY_TITLE,
        body=REPORT_READY_BODY,
        data={
            "type": "report_ready",
            "report_id": str(linked_report_id or ""),
            "click_action": "FLUTTER_NOTIFICATION_CLICK",
        },
    )
    db.commit()
    return result

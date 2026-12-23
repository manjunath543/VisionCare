from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_admin
from app.core.roles import ADMIN, PATIENT
from app.database import get_db
from app.models import Patient, Prediction, Report, RetinaScan, User
from app.services.fcm_service import notify_report_ready
from app.services.report_service import (
    ensure_reports_dir,
    generate_screening_pdf,
    recommendation_for,
)

router = APIRouter(prefix="/api/reports", tags=["reports"])


class GenerateReportRequest(BaseModel):
    prediction_id: int | None = None
    scan_id: int | None = None


class ClassProbabilities(BaseModel):
    normal: float = 0
    diabetic_retinopathy: float = 0
    glaucoma: float = 0
    cataract: float = 0
    amd: float = 0


class ReportOut(BaseModel):
    report_id: int
    id: int
    patient_id: str
    patient_name: str
    date: datetime
    retinal_image: str
    scan_id: str
    prediction: str
    confidence: float
    probabilities: ClassProbabilities
    pdf_url: str
    download_url: str
    summary: str
    prediction_id: int
    created_at: datetime


def _patient_for_prediction(db: Session, prediction: Prediction) -> tuple[RetinaScan, Patient]:
    scan = db.get(RetinaScan, prediction.retina_scan_id)
    if scan is None:
        raise HTTPException(status_code=404, detail="Scan not found for this prediction")
    patient = db.get(Patient, scan.patient_id)
    if patient is None:
        raise HTTPException(status_code=404, detail="Patient not found for this scan")
    return scan, patient


def _get_prediction(db: Session, body: GenerateReportRequest) -> Prediction:
    if body.prediction_id is not None:
        prediction = db.get(Prediction, body.prediction_id)
        if prediction is None:
            raise HTTPException(status_code=404, detail="Prediction not found")
        return prediction
    if body.scan_id is not None:
        prediction = (
            db.query(Prediction)
            .filter(Prediction.retina_scan_id == body.scan_id)
            .order_by(Prediction.id.desc())
            .first()
        )
        if prediction is None:
            raise HTTPException(
                status_code=404,
                detail="No AI prediction found for this scan. Analyze the scan first.",
            )
        return prediction
    raise HTTPException(
        status_code=400,
        detail="Provide prediction_id or scan_id",
    )


def _can_access_report(user: User, patient: Patient) -> bool:
    if user.role == ADMIN:
        return True
    if user.role == PATIENT and patient.user_id == user.id:
        return True
    return False


def _report_payload(db: Session, report: Report) -> dict:
    prediction = db.get(Prediction, report.prediction_id)
    if prediction is None:
        raise HTTPException(status_code=404, detail="Prediction not found")
    scan, patient = _patient_for_prediction(db, prediction)
    probs = prediction.probabilities or {}
    image_url = f"/api/media/retina/{scan.filename}" if scan.filename else ""
    pdf_url = f"/api/reports/{report.id}/download"
    return {
        "report_id": report.id,
        "id": report.id,
        "patient_id": patient.patient_code or str(patient.id),
        "patient_name": patient.full_name,
        "date": report.created_at,
        "retinal_image": image_url,
        "scan_id": str(scan.id),
        "prediction": prediction.predicted_class,
        "confidence": prediction.confidence,
        "probabilities": {
            "normal": float(probs.get("normal", 0)),
            "diabetic_retinopathy": float(probs.get("diabetic_retinopathy", 0)),
            "glaucoma": float(probs.get("glaucoma", 0)),
            "cataract": float(probs.get("cataract", 0)),
            "amd": float(probs.get("amd", 0)),
        },
        "pdf_url": pdf_url,
        "download_url": pdf_url,
        "summary": report.summary,
        "prediction_id": report.prediction_id,
        "created_at": report.created_at,
    }


def list_reports_for_patient(db: Session, patient: Patient) -> list[dict]:
    reports = (
        db.query(Report)
        .join(Prediction, Report.prediction_id == Prediction.id)
        .join(RetinaScan, Prediction.retina_scan_id == RetinaScan.id)
        .filter(RetinaScan.patient_id == patient.id)
        .order_by(Report.id.desc())
        .all()
    )
    return [_report_payload(db, item) for item in reports]


@router.post("/generate", response_model=ReportOut, status_code=status.HTTP_201_CREATED)
def generate_report(
    body: GenerateReportRequest,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    prediction = _get_prediction(db, body)
    scan, patient = _patient_for_prediction(db, prediction)
    rec = recommendation_for(prediction.predicted_class)

    existing = db.query(Report).filter(Report.prediction_id == prediction.id).one_or_none()
    reports_dir = ensure_reports_dir()
    filename = f"visioncare_report_{patient.id}_{prediction.id}.pdf"
    dest = reports_dir / filename

    generate_screening_pdf(
        dest=dest,
        patient_name=patient.full_name,
        patient_id=patient.patient_code or str(patient.id),
        age=str(patient.age) if patient.age is not None else "—",
        gender=patient.gender or patient.sex or "—",
        date_text=prediction.created_at.strftime("%Y-%m-%d %H:%M") if prediction.created_at else "—",
        image_path=Path(scan.image_path) if scan.image_path else None,
        disease=prediction.predicted_class,
        confidence=float(prediction.confidence),
        probabilities=prediction.probabilities or {},
    )

    if existing is None:
        report = Report(
            prediction_id=prediction.id,
            summary=rec,
            file_path=str(dest),
        )
        db.add(report)
    else:
        report = existing
        report.summary = rec
        report.file_path = str(dest)

    db.commit()
    db.refresh(report)

    # In-app + FCM push (generic text only — no diagnosis/PHI in push body)
    try:
        notify_report_ready(db, patient=patient, report_id=report.id)
    except Exception:
        # Never block PDF generation if notification delivery fails
        pass

    return _report_payload(db, report)


@router.get("", response_model=list[ReportOut])
def list_all_reports(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    reports = db.query(Report).order_by(Report.id.desc()).all()
    return [_report_payload(db, item) for item in reports]


@router.get("/{id}", response_model=ReportOut)
def get_report(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    report = db.get(Report, id)
    if report is None:
        raise HTTPException(status_code=404, detail="Report not found")
    prediction = db.get(Prediction, report.prediction_id)
    _, patient = _patient_for_prediction(db, prediction)
    if not _can_access_report(current_user, patient):
        raise HTTPException(
            status_code=403,
            detail="You cannot access another patient's data",
        )
    return _report_payload(db, report)


@router.get("/{id}/download")
def download_report(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    report = db.get(Report, id)
    if report is None:
        raise HTTPException(status_code=404, detail="Report not found")
    prediction = db.get(Prediction, report.prediction_id)
    _, patient = _patient_for_prediction(db, prediction)
    if not _can_access_report(current_user, patient):
        raise HTTPException(
            status_code=403,
            detail="You cannot access another patient's data",
        )
    path = Path(report.file_path or "").resolve()
    reports_root = ensure_reports_dir().resolve()
    try:
        path.relative_to(reports_root)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail="PDF file is missing on disk") from exc
    if not path.is_file():
        raise HTTPException(status_code=404, detail="PDF file is missing on disk")
    return FileResponse(
        path,
        media_type="application/pdf",
        filename=path.name,
    )

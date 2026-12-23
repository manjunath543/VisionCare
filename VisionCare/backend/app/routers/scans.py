from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.deps import require_admin
from app.database import get_db
from app.models import Patient, Prediction, RetinaScan, User
from app.services.ai_service import ImageValidationError, MAX_UPLOAD_BYTES, predict_from_path
from app.services.scan_service import save_retina_image

router = APIRouter(prefix="/api/scans", tags=["scans"])


class ScanUploadResponse(BaseModel):
    scan_id: str
    patient_id: str
    image_url: str
    status: str


class AnalyzeResponse(BaseModel):
    scan_id: str
    patient_id: str
    prediction_id: int
    disease: str
    confidence: float
    normal: float
    diabetic_retinopathy: float
    glaucoma: float
    cataract: float
    amd: float
    timestamp: datetime
    status: str


def _resolve_patient(db: Session, patient_id: str) -> Patient:
    value = patient_id.strip()
    patient = None
    if value.isdigit():
        patient = db.get(Patient, int(value))
    if patient is None:
        patient = db.query(Patient).filter(Patient.patient_code == value.upper()).one_or_none()
    if patient is None:
        patient = db.query(Patient).filter(Patient.patient_code == value).one_or_none()
    if patient is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")
    return patient


@router.post("/upload", response_model=ScanUploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_scan(
    patient_id: str = Form(..., description="Patient numeric id or code, e.g. 7 or VC-0007"),
    file: UploadFile = File(..., description="Retinal fundus image"),
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    patient = _resolve_patient(db, patient_id)
    data = await file.read()
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Image is too large. Maximum size is 20 MB.",
        )
    try:
        stored_name, dest = save_retina_image(file, data)
    except ImageValidationError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    scan = RetinaScan(
        patient_id=patient.id,
        filename=stored_name,
        image_path=str(dest),
        status="uploaded",
    )
    db.add(scan)
    db.commit()
    db.refresh(scan)

    return ScanUploadResponse(
        scan_id=str(scan.id),
        patient_id=patient.patient_code or str(patient.id),
        image_url=f"/api/media/retina/{stored_name}",
        status="uploaded",
    )


@router.get("")
def list_scans(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    scans = db.query(RetinaScan).order_by(RetinaScan.id.asc()).all()
    out = []
    for scan in scans:
        patient = db.get(Patient, scan.patient_id)
        out.append(
            {
                "scan_id": str(scan.id),
                "patient_id": patient.patient_code if patient else str(scan.patient_id),
                "patient_numeric_id": scan.patient_id,
                "filename": scan.filename,
                "image_url": f"/api/media/retina/{scan.filename}",
                "status": scan.status,
            }
        )
    return out


@router.get("/{scan_id}")
def get_scan(
    scan_id: str,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    scan = _resolve_scan(db, scan_id)
    patient = db.get(Patient, scan.patient_id)
    prediction = (
        db.query(Prediction)
        .filter(Prediction.retina_scan_id == scan.id)
        .order_by(Prediction.id.desc())
        .first()
    )
    payload = {
        "scan_id": str(scan.id),
        "patient_id": patient.patient_code if patient else str(scan.patient_id),
        "patient_numeric_id": scan.patient_id,
        "patient_name": patient.full_name if patient else None,
        "filename": scan.filename,
        "image_url": f"/api/media/retina/{scan.filename}",
        "status": scan.status,
        "prediction": None,
    }
    if prediction is not None:
        probs = prediction.probabilities or {}
        payload["prediction"] = {
            "prediction_id": prediction.id,
            "disease": prediction.predicted_class,
            "confidence": prediction.confidence,
            "normal": probs.get("normal", 0),
            "diabetic_retinopathy": probs.get("diabetic_retinopathy", 0),
            "glaucoma": probs.get("glaucoma", 0),
            "cataract": probs.get("cataract", 0),
            "amd": probs.get("amd", 0),
            "timestamp": prediction.created_at,
        }
    return payload


def _resolve_scan(db: Session, scan_id: str) -> RetinaScan:
    value = scan_id.strip()
    scan = None
    if value.isdigit():
        scan = db.get(RetinaScan, int(value))
    if scan is None:
        name = Path(value).name
        scan = db.query(RetinaScan).filter(RetinaScan.filename == name).one_or_none()
    if scan is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scan not found")
    return scan


@router.post("/{scan_id}/analyze", response_model=AnalyzeResponse)
def analyze_scan(
    scan_id: str,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    scan = _resolve_scan(db, scan_id)

    image_path = Path(scan.image_path)
    if not image_path.is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scan image file is missing on disk",
        )

    try:
        result = predict_from_path(image_path)
    except ImageValidationError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc)) from exc

    probs = result["probabilities"]
    prediction = Prediction(
        retina_scan_id=scan.id,
        predicted_class=result["prediction"],
        confidence=result["confidence"],
        probabilities=probs,
    )
    scan.status = "analyzed"
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    db.refresh(scan)

    patient = db.get(Patient, scan.patient_id)
    return AnalyzeResponse(
        scan_id=str(scan.id),
        patient_id=patient.patient_code if patient else str(scan.patient_id),
        prediction_id=prediction.id,
        disease=prediction.predicted_class,
        confidence=prediction.confidence,
        normal=probs["normal"],
        diabetic_retinopathy=probs["diabetic_retinopathy"],
        glaucoma=probs["glaucoma"],
        cataract=probs["cataract"],
        amd=probs["amd"],
        timestamp=prediction.created_at,
        status=scan.status,
    )

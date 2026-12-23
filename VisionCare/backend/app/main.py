from contextlib import asynccontextmanager

from pathlib import Path

from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from sqlalchemy.exc import SQLAlchemyError

from app.config import get_settings
from app.core.deps import require_admin
from app.database import check_connection, ensure_schema
from app.models import (  # noqa: F401
    Appointment,
    DeviceToken,
    Notification,
    Patient,
    Prediction,
    Report,
    RetinaScan,
    User,
)
from app.routers.appointments import router as appointments_router
from app.routers.auth import router as auth_router
from app.routers.media import router as media_router
from app.routers.notifications import router as notifications_router
from app.routers.patients import router as patients_router
from app.routers.reports import router as reports_router
from app.routers.scans import router as scans_router
from app.services.ai_service import (
    MAX_UPLOAD_BYTES,
    ImageValidationError,
    load_model,
    predict_from_bytes,
)
from app.services.report_service import ensure_reports_dir
from app.services.scan_service import ensure_upload_dir

db_status = "disconnected"


@asynccontextmanager
async def lifespan(_app: FastAPI):
    global db_status
    try:
        check_connection()
        ensure_schema()
        ensure_upload_dir()
        ensure_reports_dir()
        db_status = "connected"
    except SQLAlchemyError:
        db_status = "disconnected"
    load_model()
    yield


app = FastAPI(
    title="VisionCare API",
    description="RetinaSense screening API with JWT authentication.",
    lifespan=lifespan,
)

_settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=_settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
    allow_headers=["Authorization", "Content-Type", "Accept"],
)

app.include_router(auth_router)
app.include_router(patients_router)
app.include_router(scans_router)
app.include_router(reports_router)
app.include_router(appointments_router)
app.include_router(notifications_router)
app.include_router(media_router)

ensure_upload_dir()
# Retinal images are NOT publicly mounted — use /api/media/retina/{filename} with JWT.


class Probabilities(BaseModel):
    normal: float
    diabetic_retinopathy: float
    glaucoma: float
    cataract: float
    amd: float


class PredictResponse(BaseModel):
    prediction: str
    confidence: float = Field(description="Top-class probability as a percentage")
    probabilities: Probabilities


@app.get("/health")
def health():
    return {
        "status": "VisionCare API running",
        "database": db_status,
    }


@app.get("/download/app")
def download_patient_apk():
    apk_path = Path(__file__).resolve().parents[2] / "VisionCare.apk"
    if not apk_path.is_file():
        raise HTTPException(status_code=404, detail="VisionCare.apk not found")
    return FileResponse(
        path=apk_path,
        media_type="application/vnd.android.package-archive",
        filename="VisionCare.apk",
    )


@app.post("/api/predict", response_model=PredictResponse)
async def predict(
    file: UploadFile = File(..., description="Retinal fundus image"),
    _admin: User = Depends(require_admin),
):
    data = await file.read()
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=400, detail="Image is too large. Maximum size is 20 MB.")
    try:
        return predict_from_bytes(file.filename, data)
    except ImageValidationError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

"""Authenticated media endpoints for retinal images (no public /uploads)."""

from pathlib import Path

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from fastapi.responses import FileResponse
from jwt import InvalidTokenError
from sqlalchemy.orm import Session

from app.core.deps import _clean_token
from app.core.roles import ADMIN, PATIENT
from app.core.security import decode_access_token
from app.database import get_db
from app.models import Patient, RetinaScan, User
from app.services.scan_service import UPLOAD_DIR

router = APIRouter(prefix="/api/media", tags=["media"])


def _resolve_user(
    db: Session,
    authorization: str | None,
    access_token: str | None,
) -> User:
    raw = None
    if authorization and authorization.lower().startswith("bearer "):
        raw = authorization[7:]
    elif access_token:
        raw = access_token
    if not raw:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        payload = decode_access_token(_clean_token(raw))
        user_id = int(payload.get("sub", ""))
    except (InvalidTokenError, ValueError, TypeError) as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found or inactive",
        )
    return user


def _can_view_scan(user: User, scan: RetinaScan, db: Session) -> bool:
    if user.role == ADMIN:
        return True
    if user.role == PATIENT:
        own = db.query(Patient).filter(Patient.user_id == user.id).one_or_none()
        return own is not None and own.id == scan.patient_id
    return False


@router.get("/retina/{filename}")
def get_retina_image(
    filename: str,
    db: Session = Depends(get_db),
    authorization: str | None = Header(default=None),
    access_token: str | None = Query(default=None),
):
    """Serve a retinal image only to admins or the owning patient."""
    safe_name = Path(filename).name
    if safe_name != filename or ".." in filename:
        raise HTTPException(status_code=400, detail="Invalid filename")

    user = _resolve_user(db, authorization, access_token)
    scan = db.query(RetinaScan).filter(RetinaScan.filename == safe_name).one_or_none()
    if scan is None:
        raise HTTPException(status_code=404, detail="Image not found")
    if not _can_view_scan(user, scan, db):
        raise HTTPException(
            status_code=403,
            detail="You cannot access another patient's data",
        )

    path = (UPLOAD_DIR / safe_name).resolve()
    upload_root = UPLOAD_DIR.resolve()
    try:
        path.relative_to(upload_root)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail="Image file missing") from exc
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Image file missing")

    media = "image/jpeg"
    suffix = path.suffix.lower()
    if suffix in {".png"}:
        media = "image/png"
    elif suffix in {".webp"}:
        media = "image/webp"
    elif suffix in {".bmp"}:
        media = "image/bmp"
    elif suffix in {".tif", ".tiff"}:
        media = "image/tiff"

    return FileResponse(path, media_type=media, filename=safe_name)

from __future__ import annotations

import uuid
from pathlib import Path

from fastapi import UploadFile

from app.services.ai_service import (
    ALLOWED_EXTENSIONS,
    MAX_UPLOAD_BYTES,
    ImageValidationError,
    decode_image,
    validate_image,
)

BACKEND_ROOT = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BACKEND_ROOT / "uploads" / "retina"


def ensure_upload_dir() -> Path:
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    return UPLOAD_DIR


def safe_extension(filename: str | None) -> str:
    suffix = Path(filename or "").suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise ImageValidationError(
            f"Unsupported file type '{suffix or 'unknown'}'. Use JPEG, PNG, BMP, TIFF, or WebP."
        )
    return suffix


def make_safe_filename(original_name: str | None) -> str:
    return f"{uuid.uuid4().hex}{safe_extension(original_name)}"


def save_retina_image(file: UploadFile, data: bytes) -> tuple[str, Path]:
    validate_image(file.filename, data)
    decode_image(data)
    filename = make_safe_filename(file.filename)
    folder = ensure_upload_dir()
    dest = folder / filename
    dest.write_bytes(data)
    return filename, dest

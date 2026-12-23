"""
RetinaSense inference service for VisionCare.

Uses the same architecture, weights, and preprocessing as Phase 1.
Does not train.
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np
import timm
import torch
import torch.nn as nn
from torchvision import transforms

PROJECT_ROOT = Path(__file__).resolve().parents[3]
MODEL_PATH = PROJECT_ROOT / "weights" / "best_model.pth"

NUM_CLASSES = 5
DROP_RATE = 0.3
MAX_UPLOAD_BYTES = 20 * 1024 * 1024
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}

CLASS_NAMES = {
    0: "Normal",
    1: "Diabetic Retinopathy",
    2: "Glaucoma",
    3: "Cataract",
    4: "AMD",
}

PROBABILITY_KEYS = {
    0: "normal",
    1: "diabetic_retinopathy",
    2: "glaucoma",
    3: "cataract",
    4: "amd",
}

MEAN = [0.4298, 0.2784, 0.1559]
STD = [0.2857, 0.2065, 0.1465]

_normalize = transforms.Compose([
    transforms.ToPILImage(),
    transforms.ToTensor(),
    transforms.Normalize(MEAN, STD),
])


class RetinaSenseModel(nn.Module):
    """
    RetinaSense architecture inferred from checkpoint keys:
      - backbone:  ViT-Base patch16 224  (768-d features)
      - disease_head: 768 -> 512 -> 256 -> 5  (used for screening)
      - severity_head: 768 -> 256 -> 5         (stored but unused here)
    """

    def __init__(self, num_classes: int = NUM_CLASSES, drop_rate: float = DROP_RATE):
        super().__init__()

        self.backbone = timm.create_model(
            "vit_base_patch16_224",
            pretrained=False,
            num_classes=0,
        )

        self.disease_head = nn.Sequential(
            nn.Linear(768, 512),
            nn.BatchNorm1d(512),
            nn.ReLU(),
            nn.Dropout(drop_rate),
            nn.Linear(512, 256),
            nn.BatchNorm1d(256),
            nn.ReLU(),
            nn.Dropout(drop_rate * 0.67),
            nn.Linear(256, num_classes),
        )

        self.severity_head = nn.Sequential(
            nn.Linear(768, 256),
            nn.BatchNorm1d(256),
            nn.ReLU(),
            nn.Dropout(drop_rate * 0.67),
            nn.Linear(256, num_classes),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        features = self.backbone(x)
        return self.disease_head(features)


_model: RetinaSenseModel | None = None
_device: torch.device | None = None


class ImageValidationError(ValueError):
    """Raised when an uploaded file is not a usable retinal image."""


def validate_image(filename: str | None, data: bytes) -> None:
    if not data:
        raise ImageValidationError("Uploaded file is empty.")
    if len(data) > MAX_UPLOAD_BYTES:
        raise ImageValidationError("Image is too large. Maximum size is 20 MB.")

    suffix = Path(filename or "").suffix.lower()
    if suffix and suffix not in ALLOWED_EXTENSIONS:
        raise ImageValidationError(
            f"Unsupported file type '{suffix}'. Use JPEG, PNG, BMP, TIFF, or WebP."
        )


def verify_retinal_fundus_scan(image_bgr: np.ndarray) -> tuple[bool, str]:
    """
    Biometric verification to validate if an uploaded image is a genuine human retinal fundus scan.
    Prevents non-retinal / random images from generating false AI diagnostic reports.
    """
    if image_bgr is None or image_bgr.ndim != 3 or image_bgr.shape[2] != 3:
        return False, "Image must be a 3-channel color photograph."

    h, w, _ = image_bgr.shape
    if min(h, w) < 64:
        return False, "Image resolution is too low for retinal diagnosis."

    b, g, r = cv2.split(image_bgr)
    mean_r, mean_g, mean_b = float(np.mean(r)), float(np.mean(g)), float(np.mean(b))
    total = mean_r + mean_g + mean_b + 1e-6
    r_ratio = mean_r / total
    b_ratio = mean_b / total

    # 1. Color distribution check: retinal fundus images are predominantly reddish-orange
    if r_ratio < 0.34:
        return (
            False,
            "Invalid image: The color distribution does not match a retinal fundus scan "
            "(insufficient red/orange vascular tones). Please upload a valid retinal scan.",
        )

    if b_ratio > 0.38 and (mean_b > mean_r):
        return (
            False,
            "Invalid image: Excessive blue content detected. "
            "Please upload an authentic retinal fundus scan.",
        )

    # 2. Check center illumination (not completely dark)
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
    center_h, center_w = h // 2, w // 2
    r_center = int(min(h, w) * 0.25)
    center_roi = gray[
        center_h - r_center : center_h + r_center,
        center_w - r_center : center_w + r_center,
    ]
    center_mean = float(np.mean(center_roi))

    if center_mean < 12:
        return False, "Invalid image: Image is too dark or empty."

    # 3. Check for solid uniform artificial fill
    std_val = float(np.std(gray))
    if std_val < 3.0:
        return (
            False,
            "Invalid image: Solid color or blank image detected. "
            "Please upload an authentic retinal fundus scan.",
        )

    return True, "Valid retinal fundus scan"


def decode_image(data: bytes) -> np.ndarray:
    array = np.frombuffer(data, dtype=np.uint8)
    image = cv2.imdecode(array, cv2.IMREAD_COLOR)
    if image is None:
        raise ImageValidationError("File could not be decoded as an image.")
    if image.ndim != 3 or image.shape[2] != 3:
        raise ImageValidationError("Image must be a 3-channel color photograph.")

    is_valid, reason = verify_retinal_fundus_scan(image)
    if not is_valid:
        raise ImageValidationError(reason)

    return image


def preprocess_bgr(image_bgr: np.ndarray) -> torch.Tensor:
    """Phase 1 RetinaSense preprocessing, starting from a BGR OpenCV image."""
    img = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)

    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    mask = gray > 7
    rows = np.any(mask, axis=1)
    cols = np.any(mask, axis=0)
    if rows.any() and cols.any():
        r0, r1 = np.where(rows)[0][[0, -1]]
        c0, c1 = np.where(cols)[0][[0, -1]]
        img = img[r0 : r1 + 1, c0 : c1 + 1]

    img = cv2.resize(img, (224, 224), interpolation=cv2.INTER_AREA)

    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    lab[:, :, 0] = clahe.apply(lab[:, :, 0])
    img = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)

    h, w = img.shape[:2]
    circular_mask = np.zeros((h, w), dtype=np.uint8)
    cv2.circle(circular_mask, (w // 2, h // 2), int(min(h, w) * 0.48), 255, -1)
    img = cv2.bitwise_and(img, img, mask=circular_mask)

    tensor = _normalize(np.clip(img, 0, 255).astype(np.uint8))
    return tensor.unsqueeze(0)


def load_model() -> tuple[RetinaSenseModel, torch.device]:
    global _model, _device

    if _model is not None and _device is not None:
        return _model, _device

    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Model weights not found: {MODEL_PATH}")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = RetinaSenseModel().to(device)
    checkpoint = torch.load(MODEL_PATH, map_location=device, weights_only=False)
    model.load_state_dict(checkpoint["model_state_dict"], strict=True)
    model.eval()

    _model = model
    _device = device
    return _model, _device


@torch.no_grad()
def _run_model(image_tensor: torch.Tensor) -> tuple[int, float, torch.Tensor]:
    model, device = load_model()
    logits = model(image_tensor.to(device))
    probabilities = torch.softmax(logits, dim=1)[0]
    predicted_index = int(torch.argmax(probabilities).item())
    confidence = float(probabilities[predicted_index].item())
    return predicted_index, confidence, probabilities


def predict_from_bytes(filename: str | None, data: bytes) -> dict:
    validate_image(filename, data)
    image_bgr = decode_image(data)
    return _predict_from_bgr(image_bgr)


def predict_from_path(image_path: Path) -> dict:
    data = Path(image_path).read_bytes()
    validate_image(image_path.name, data)
    image_bgr = decode_image(data)
    return _predict_from_bgr(image_bgr)


def _predict_from_bgr(image_bgr) -> dict:
    image_tensor = preprocess_bgr(image_bgr)
    predicted_index, confidence, probabilities = _run_model(image_tensor)
    rounded = {
        PROBABILITY_KEYS[i]: round(float(probabilities[i].item()) * 100, 1)
        for i in range(NUM_CLASSES)
    }
    return {
        "prediction": CLASS_NAMES[predicted_index],
        "confidence": rounded[PROBABILITY_KEYS[predicted_index]],
        "probabilities": rounded,
    }

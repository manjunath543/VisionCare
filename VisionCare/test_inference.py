"""
VisionCare Phase 1 — RetinaSense single-image inference test.

Loads best_model.pth, preprocesses one fundus image, and prints
class probabilities plus the predicted disease class.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
import torch
import torch.nn as nn
import timm
from torchvision import transforms

# ---------------------------------------------------------------------------
# Paths (relative to this script / project root)
# ---------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_ROOT / "weights" / "best_model.pth"
DEFAULT_IMAGE = (
    PROJECT_ROOT / "dataset" / "preprocessed_images" / "0_right.jpg"
)

# ---------------------------------------------------------------------------
# Model configuration (verified against best_model.pth checkpoint)
# ---------------------------------------------------------------------------

NUM_CLASSES = 5
DROP_RATE = 0.3

CLASS_NAMES = {
    0: "Normal",
    1: "Diabetic Retinopathy",
    2: "Glaucoma",
    3: "Cataract",
    4: "AMD",
}

MEAN = [0.4298, 0.2784, 0.1559]
STD = [0.2857, 0.2065, 0.1465]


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


# ---------------------------------------------------------------------------
# Preprocessing (matches RetinaSense training pipeline)
# ---------------------------------------------------------------------------

_normalize = transforms.Compose([
    transforms.ToPILImage(),
    transforms.ToTensor(),
    transforms.Normalize(MEAN, STD),
])


def preprocess(image_path: Path) -> torch.Tensor:
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Image not found or unreadable: {image_path}")

    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Crop black fundus borders
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    mask = gray > 7
    rows = np.any(mask, axis=1)
    cols = np.any(mask, axis=0)
    if rows.any() and cols.any():
        r0, r1 = np.where(rows)[0][[0, -1]]
        c0, c1 = np.where(cols)[0][[0, -1]]
        img = img[r0 : r1 + 1, c0 : c1 + 1]

    img = cv2.resize(img, (224, 224), interpolation=cv2.INTER_AREA)

    # CLAHE contrast enhancement on L channel
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    lab[:, :, 0] = clahe.apply(lab[:, :, 0])
    img = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)

    # Circular fundus mask
    h, w = img.shape[:2]
    circular_mask = np.zeros((h, w), dtype=np.uint8)
    cv2.circle(circular_mask, (w // 2, h // 2), int(min(h, w) * 0.48), 255, -1)
    img = cv2.bitwise_and(img, img, mask=circular_mask)

    tensor = _normalize(np.clip(img, 0, 255).astype(np.uint8))
    return tensor.unsqueeze(0)


# ---------------------------------------------------------------------------
# Inference
# ---------------------------------------------------------------------------

def load_model(device: torch.device) -> RetinaSenseModel:
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Model weights not found: {MODEL_PATH}")

    model = RetinaSenseModel().to(device)
    checkpoint = torch.load(MODEL_PATH, map_location=device, weights_only=False)
    model.load_state_dict(checkpoint["model_state_dict"], strict=True)
    model.eval()
    return model


@torch.no_grad()
def predict(model: RetinaSenseModel, image_tensor: torch.Tensor, device: torch.device):
    logits = model(image_tensor.to(device))
    probabilities = torch.softmax(logits, dim=1)[0]
    predicted_index = int(torch.argmax(probabilities).item())
    confidence = float(probabilities[predicted_index].item())
    return predicted_index, confidence, probabilities


def print_results(
    image_path: Path,
    predicted_index: int,
    confidence: float,
    probabilities: torch.Tensor,
) -> None:
    width = 52
    print()
    print("=" * width)
    print("           VisionCare - RetinaSense Inference")
    print("=" * width)
    print(f"\nImage      : {image_path}")
    print(f"Model      : {MODEL_PATH.name}")
    print("\nClass Probabilities:")
    print("-" * width)

    for class_id in range(NUM_CLASSES):
        prob = float(probabilities[class_id].item()) * 100
        marker = " <--" if class_id == predicted_index else ""
        print(
            f"  {class_id} = {CLASS_NAMES[class_id]:<22}: {prob:6.2f}%{marker}"
        )

    print("-" * width)
    print(
        f"\nPredicted Class : {predicted_index} = "
        f"{CLASS_NAMES[predicted_index]}"
    )
    print(f"Confidence      : {confidence * 100:.2f}%")
    print("\n" + "=" * width)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run RetinaSense inference on a single fundus image."
    )
    parser.add_argument(
        "--image",
        type=Path,
        default=DEFAULT_IMAGE,
        help=f"Path to fundus image (default: {DEFAULT_IMAGE.name})",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    image_path = args.image.resolve()

    if not image_path.is_file():
        print(f"ERROR: Image not found: {image_path}", file=sys.stderr)
        return 1

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")

    print("Loading RetinaSense model...")
    model = load_model(device)
    print("Model loaded successfully.")

    print(f"Preprocessing: {image_path.name}")
    image_tensor = preprocess(image_path)

    print("Running inference...")
    predicted_index, confidence, probabilities = predict(model, image_tensor, device)
    print_results(image_path, predicted_index, confidence, probabilities)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

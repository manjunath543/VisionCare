import torch
import torch.nn as nn
import timm
import cv2
import numpy as np
from torchvision import transforms
import os

# =========================
# SETTINGS
# =========================

MODEL_PATH = "weights/best_model.pth"

# Change this to your retinal image
IMAGE_PATH = "test_image.jpg"

CLASS_NAMES = [
    "Normal",
    "Diabetes/DR",
    "Glaucoma",
    "Cataract",
    "AMD"
]

MEAN = [0.4298, 0.2784, 0.1559]
STD = [0.2857, 0.2065, 0.1465]


# =========================
# MODEL ARCHITECTURE
# =========================

class HybridRetinaModel(nn.Module):

    def __init__(self, num_classes=5, drop_rate=0.3):
        super().__init__()

        self.efficientnet = timm.create_model(
            "efficientnet_b3",
            pretrained=False,
            num_classes=0
        )

        self.vit = timm.create_model(
            "vit_base_patch16_224",
            pretrained=False,
            num_classes=0
        )

        self.classifier = nn.Sequential(
            nn.Linear(2304, 512),
            nn.BatchNorm1d(512),
            nn.ReLU(),
            nn.Dropout(drop_rate),

            nn.Linear(512, 256),
            nn.BatchNorm1d(256),
            nn.ReLU(),
            nn.Dropout(drop_rate * 0.67),

            nn.Linear(256, num_classes)
        )

    def forward(self, x):

        eff_features = self.efficientnet(x)
        vit_features = self.vit(x)

        fused = torch.cat(
            [eff_features, vit_features],
            dim=1
        )

        return self.classifier(fused)


# =========================
# IMAGE PREPROCESSING
# =========================

normalize = transforms.Compose([
    transforms.ToPILImage(),
    transforms.ToTensor(),
    transforms.Normalize(MEAN, STD)
])


def preprocess(image_path):

    img = cv2.imread(image_path)

    if img is None:
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    img = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2RGB
    )

    # Crop black borders
    gray = cv2.cvtColor(
        img,
        cv2.COLOR_RGB2GRAY
    )

    mask = gray > 7

    rows = np.any(mask, axis=1)
    cols = np.any(mask, axis=0)

    if rows.any() and cols.any():

        r0, r1 = np.where(rows)[0][[0, -1]]
        c0, c1 = np.where(cols)[0][[0, -1]]

        img = img[
            r0:r1 + 1,
            c0:c1 + 1
        ]

    # Resize
    img = cv2.resize(
        img,
        (224, 224),
        interpolation=cv2.INTER_AREA
    )

    # CLAHE
    lab = cv2.cvtColor(
        img,
        cv2.COLOR_RGB2LAB
    )

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    lab[:, :, 0] = clahe.apply(
        lab[:, :, 0]
    )

    img = cv2.cvtColor(
        lab,
        cv2.COLOR_LAB2RGB
    )

    # Circular mask
    h, w = img.shape[:2]

    circular_mask = np.zeros(
        (h, w),
        dtype=np.uint8
    )

    cv2.circle(
        circular_mask,
        (w // 2, h // 2),
        int(min(h, w) * 0.48),
        255,
        -1
    )

    img = cv2.bitwise_and(
        img,
        img,
        mask=circular_mask
    )

    tensor = normalize(
        np.clip(
            img,
            0,
            255
        ).astype(np.uint8)
    )

    return tensor.unsqueeze(0)


# =========================
# LOAD MODEL
# =========================

print("\nLoading RetinaSense model...")

device = torch.device(
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)

print("Device:", device)

model = HybridRetinaModel(
    num_classes=5
).to(device)

checkpoint = torch.load(
    MODEL_PATH,
    map_location=device,
    weights_only=False
)

model.load_state_dict(
    checkpoint["model_state_dict"]
)

model.eval()

print("Model loaded successfully!")


# =========================
# PREDICTION
# =========================

print("\nProcessing image...")

x = preprocess(
    IMAGE_PATH
).to(device)

with torch.no_grad():

    logits = model(x)

    probabilities = torch.softmax(
        logits,
        dim=1
    )[0]

# Get prediction
prediction_index = torch.argmax(
    probabilities
).item()

prediction = CLASS_NAMES[
    prediction_index
]

confidence = probabilities[
    prediction_index
].item() * 100


# =========================
# DISPLAY RESULT
# =========================

print("\n" + "=" * 45)
print("       RETINASENSE AI RESULT")
print("=" * 45)

print(
    f"\nPrediction : {prediction}"
)

print(
    f"Confidence : {confidence:.2f}%"
)

print("\nClass Probabilities:")

for name, probability in zip(
    CLASS_NAMES,
    probabilities
):

    print(
        f"{name:<18} : "
        f"{probability.item() * 100:.2f}%"
    )

print("\n" + "=" * 45)
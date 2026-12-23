"""
VisionCare — ODIR-5K command-line testing utility.

Reads dataset/full_df.csv, matches filenames in dataset/preprocessed_images/,
lets you pick an image from N/D/G/C/A, and runs the existing RetinaSense model.
Does not train.
"""

from __future__ import annotations

import argparse
import ast
import csv
import random
import sys
from pathlib import Path

import torch

from test_inference import (
    CLASS_NAMES,
    NUM_CLASSES,
    load_model,
    predict,
    preprocess,
)

PROJECT_ROOT = Path(__file__).resolve().parent
CSV_PATH = PROJECT_ROOT / "dataset" / "full_df.csv"
IMAGES_DIR = PROJECT_ROOT / "dataset" / "preprocessed_images"

# ODIR codes the 5-class RetinaSense model was trained on
TEST_CLASSES = {
    "N": "Normal",
    "D": "Diabetic Retinopathy",
    "G": "Glaucoma",
    "C": "Cataract",
    "A": "AMD",
}

CODE_TO_INDEX = {code: i for i, code in enumerate(TEST_CLASSES)}


def parse_odir_label(raw: str) -> str:
    """Parse CSV labels field like \"['C']\" into a single ODIR code."""
    try:
        parsed = ast.literal_eval(raw)
    except (ValueError, SyntaxError):
        parsed = raw

    if isinstance(parsed, (list, tuple)):
        codes = [str(item).strip() for item in parsed if str(item).strip()]
        return codes[0] if codes else "?"
    return str(parsed).strip() or "?"


def load_catalog() -> dict[str, list[dict[str, str]]]:
    """
    Read full_df.csv and keep rows whose filename exists under
    preprocessed_images/ and whose ODIR label is N, D, G, C, or A.
    """
    if not CSV_PATH.is_file():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")
    if not IMAGES_DIR.is_dir():
        raise FileNotFoundError(f"Image folder not found: {IMAGES_DIR}")

    catalog: dict[str, list[dict[str, str]]] = {code: [] for code in TEST_CLASSES}
    seen: set[str] = set()

    with CSV_PATH.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            filename = (row.get("filename") or "").strip()
            if not filename or filename in seen:
                continue

            label = parse_odir_label(row.get("labels") or "")
            if label not in TEST_CLASSES:
                continue

            image_path = IMAGES_DIR / filename
            if not image_path.is_file():
                continue

            seen.add(filename)
            catalog[label].append(
                {
                    "filename": filename,
                    "label": label,
                    "path": str(image_path),
                }
            )

    return catalog


def print_class_menu(catalog: dict[str, list[dict[str, str]]]) -> None:
    print("\nAvailable ODIR classes (images found on disk):")
    print("-" * 52)
    for code, name in TEST_CLASSES.items():
        print(f"  {code}  {name:<22}  {len(catalog[code]):>5} images")
    print("-" * 52)


def list_images(samples: list[dict[str, str]], limit: int = 20, offset: int = 0) -> None:
    end = min(offset + limit, len(samples))
    print(f"\nShowing {offset + 1}-{end} of {len(samples)}:")
    for i in range(offset, end):
        print(f"  [{i}]  {samples[i]['filename']}")


def choose_class(catalog: dict[str, list[dict[str, str]]], preset: str | None) -> str:
    if preset:
        code = preset.upper()
        if code not in TEST_CLASSES:
            raise ValueError(f"Unknown class '{preset}'. Use one of: {', '.join(TEST_CLASSES)}")
        if not catalog[code]:
            raise ValueError(f"No preprocessed images found for class {code}.")
        return code

    print_class_menu(catalog)
    while True:
        raw = input("\nSelect class [N/D/G/C/A] (or q to quit): ").strip().upper()
        if raw in {"Q", "QUIT", "EXIT"}:
            raise SystemExit(0)
        if raw in TEST_CLASSES and catalog[raw]:
            return raw
        if raw in TEST_CLASSES:
            print(f"No images found for {raw}.")
            continue
        print("Please enter N, D, G, C, or A.")


def choose_image(
    samples: list[dict[str, str]],
    *,
    index: int | None = None,
    filename: str | None = None,
    random_pick: bool = False,
) -> dict[str, str]:
    if filename:
        name = Path(filename).name
        for sample in samples:
            if sample["filename"] == name:
                return sample
        raise FileNotFoundError(
            f"'{name}' is not in this class list (or missing from preprocessed_images/)."
        )

    if random_pick:
        return random.choice(samples)

    if index is not None:
        if index < 0 or index >= len(samples):
            raise IndexError(f"Index {index} out of range (0-{len(samples) - 1}).")
        return samples[index]

    offset = 0
    page = 20
    list_images(samples, limit=page, offset=offset)
    print("\nEnter an index, a filename, 'r' for random, 'n' for next page, or 'b' to go back.")

    while True:
        raw = input("Image: ").strip()
        if not raw:
            continue
        lower = raw.lower()
        if lower in {"b", "back"}:
            raise ValueError("back")
        if lower in {"r", "random"}:
            return random.choice(samples)
        if lower in {"n", "next"}:
            offset = offset + page if offset + page < len(samples) else 0
            list_images(samples, limit=page, offset=offset)
            continue
        if raw.isdigit():
            idx = int(raw)
            if 0 <= idx < len(samples):
                return samples[idx]
            print(f"Index must be between 0 and {len(samples) - 1}.")
            continue

        name = Path(raw).name
        for sample in samples:
            if sample["filename"] == name:
                return sample
        print(f"Filename not found in this class: {name}")


def print_result(
    sample: dict[str, str],
    predicted_index: int,
    confidence: float,
    probabilities: torch.Tensor,
) -> None:
    actual_code = sample["label"]
    actual_name = TEST_CLASSES[actual_code]
    pred_name = CLASS_NAMES[predicted_index]
    match = "MATCH" if CODE_TO_INDEX.get(actual_code) == predicted_index else "MISMATCH"

    width = 56
    print()
    print("=" * width)
    print("        VisionCare - ODIR-5K RetinaSense Test")
    print("=" * width)
    print(f"\nImage filename   : {sample['filename']}")
    print(f"Image path       : {sample['path']}")
    print(f"Actual ODIR label: {actual_code} = {actual_name}")
    print(f"AI prediction    : {predicted_index} = {pred_name}")
    print(f"Confidence       : {confidence * 100:.2f}%")
    print(f"Result           : {match}")
    print("\nProbability of all five classes:")
    print("-" * width)
    for class_id in range(NUM_CLASSES):
        prob = float(probabilities[class_id].item()) * 100
        marker = "  <-- predicted" if class_id == predicted_index else ""
        print(f"  {class_id}  {CLASS_NAMES[class_id]:<22}: {prob:6.2f}%{marker}")
    print("=" * width)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Test RetinaSense on ODIR-5K images (N/D/G/C/A). No training."
    )
    parser.add_argument(
        "--class",
        dest="odir_class",
        choices=list(TEST_CLASSES.keys()),
        help="ODIR class to test: N, D, G, C, or A",
    )
    parser.add_argument(
        "--file",
        dest="filename",
        help="Image filename from full_df.csv (must exist in preprocessed_images/)",
    )
    parser.add_argument(
        "--index",
        type=int,
        help="Index into the selected class list (see --list)",
    )
    parser.add_argument(
        "--random",
        action="store_true",
        help="Pick a random image from the selected class",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List matching images for --class and exit",
    )
    return parser.parse_args()


def run_one(model, device: torch.device, sample: dict[str, str]) -> None:
    image_path = Path(sample["path"])
    print(f"\nPreprocessing {sample['filename']} ...")
    image_tensor = preprocess(image_path)
    print("Running RetinaSense inference ...")
    predicted_index, confidence, probabilities = predict(model, image_tensor, device)
    print_result(sample, predicted_index, confidence, probabilities)


def main() -> int:
    args = parse_args()

    print("Loading ODIR catalog from dataset/full_df.csv ...")
    catalog = load_catalog()
    total = sum(len(v) for v in catalog.values())
    print(f"Matched {total} preprocessed images for N/D/G/C/A.")

    if args.list:
        if not args.odir_class:
            print_class_menu(catalog)
            print("Pass --class N|D|G|C|A with --list to print filenames.")
            return 0
        code = args.odir_class.upper()
        print_class_menu(catalog)
        list_images(catalog[code], limit=max(len(catalog[code]), 1), offset=0)
        return 0

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")
    print("Loading RetinaSense model (weights/best_model.pth) ...")
    model = load_model(device)
    print("Model loaded. No training will be performed.")

    noninteractive = any(
        [args.odir_class, args.filename, args.index is not None, args.random]
    )

    if noninteractive:
        if args.filename and not args.odir_class:
            # Resolve class from the catalog by filename.
            name = Path(args.filename).name
            sample = None
            for samples in catalog.values():
                for item in samples:
                    if item["filename"] == name:
                        sample = item
                        break
                if sample:
                    break
            if sample is None:
                print(
                    f"ERROR: {name} not found among N/D/G/C/A images in "
                    f"full_df.csv + preprocessed_images/",
                    file=sys.stderr,
                )
                return 1
        else:
            code = choose_class(catalog, args.odir_class)
            samples = catalog[code]
            pick_interactively = (
                args.index is None and not args.filename and not args.random
            )
            sample = choose_image(
                samples,
                index=args.index,
                filename=args.filename,
                random_pick=args.random,
            ) if not pick_interactively else choose_image(samples)
        run_one(model, device, sample)
        return 0

    while True:
        try:
            code = choose_class(catalog, None)
            samples = catalog[code]
            sample = choose_image(samples)
        except ValueError as exc:
            if str(exc) == "back":
                continue
            print(f"ERROR: {exc}", file=sys.stderr)
            continue

        run_one(model, device, sample)

        again = input("\nTest another image? [Y/n]: ").strip().lower()
        if again in {"n", "no", "q", "quit"}:
            break

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Download and profile Fashion-MNIST photos for N1.1."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from PIL import Image
from torchvision import datasets

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
REPORTS_DIR = ROOT / "reports"

CLASS_NAMES = [
    "T-shirt/top",
    "Trouser",
    "Pullover",
    "Dress",
    "Coat",
    "Sandal",
    "Shirt",
    "Sneaker",
    "Bag",
    "Ankle boot",
]


def build_sample_grid(
    dataset: datasets.FashionMNIST,
    out_path: Path,
    samples_per_class: int = 5,
) -> None:
    """Save a 10xN greyscale grid of sample photos (one row per class)."""
    cell = 28
    pad = 2
    width = samples_per_class * (cell + pad) + pad
    height = len(CLASS_NAMES) * (cell + pad) + pad
    canvas = Image.new("L", (width, height), color=255)

    picked: dict[int, int] = {i: 0 for i in range(len(CLASS_NAMES))}
    for img, label in dataset:
        idx = int(label)
        col = picked[idx]
        if col < samples_per_class:
            x = pad + col * (cell + pad)
            y = pad + idx * (cell + pad)
            canvas.paste(img, (x, y))
            picked[idx] += 1
        if all(v >= samples_per_class for v in picked.values()):
            break

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)


def profile_dataset(
    data_dir: Path = DATA_DIR,
    reports_dir: Path = REPORTS_DIR,
) -> dict[str, object]:
    """Download Fashion-MNIST, write reports/profile.json and reports/sample_grid.png."""
    data_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    train_ds = datasets.FashionMNIST(root=str(data_dir), train=True, download=True)
    test_ds = datasets.FashionMNIST(root=str(data_dir), train=False, download=True)

    train_counts = Counter(int(y) for y in train_ds.targets)
    test_counts = Counter(int(y) for y in test_ds.targets)

    class_balance = {
        CLASS_NAMES[i]: {
            "train": train_counts[i],
            "test": test_counts[i],
            "total": train_counts[i] + test_counts[i],
        }
        for i in range(len(CLASS_NAMES))
    }

    profile: dict[str, object] = {
        "dataset": "Fashion-MNIST",
        "num_classes": len(CLASS_NAMES),
        "classes": CLASS_NAMES,
        "image_shape": [28, 28],
        "counts": {
            "train": len(train_ds),
            "test": len(test_ds),
            "total": len(train_ds) + len(test_ds),
        },
        "class_balance": class_balance,
    }

    (reports_dir / "profile.json").write_text(
        json.dumps(profile, indent=2),
        encoding="utf-8",
    )
    build_sample_grid(train_ds, reports_dir / "sample_grid.png")
    return profile


if __name__ == "__main__":
    profile_dataset()

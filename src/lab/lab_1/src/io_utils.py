"""Environment check and image I/O utilities for Lab 1."""

from __future__ import annotations

from pathlib import Path
from typing import Union

import cv2
import numpy as np
from PIL import Image

from src.lab.lab_1.config import (
    DEFAULT_WINDOW_TITLE,
    RAW_DATA_DIR,
    SUPPORTED_BACKENDS,
    SUPPORTED_FORMATS,
)

ImageType = Union[np.ndarray, Image.Image]


def check_env() -> dict[str, str]:
    """Return installed versions of OpenCV and Pillow."""
    return {
        "opencv": cv2.__version__,
        "pillow": Image.__version__,
    }


def _validate_backend(backend: str) -> str:
    normalized = backend.strip().lower()
    if normalized not in SUPPORTED_BACKENDS:
        raise ValueError(
            f"Unsupported backend '{backend}'. Expected one of {SUPPORTED_BACKENDS}."
        )
    return normalized


def _resolve_output_path(out_path: str | Path, img_format: str | None) -> Path:
    target = Path(out_path)
    if img_format is not None:
        ext = img_format.strip().lower()
        if not ext.startswith("."):
            ext = f".{ext}"
        target = target.with_suffix(ext)

    ext = target.suffix.lower()
    if ext not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported image format '{ext}'. Expected one of {SUPPORTED_FORMATS}."
        )

    resolved = target.resolve()
    raw_resolved = RAW_DATA_DIR.resolve()
    if raw_resolved == resolved or raw_resolved in resolved.parents:
        raise PermissionError(
            f"Refusing to write inside immutable raw data directory: {RAW_DATA_DIR}"
        )
    return target


def load_image(
    path: str | Path,
    backend: str = "opencv",
    as_rgb: bool = True,
) -> ImageType:
    """Load an image from disk using OpenCV or Pillow."""
    img_path = Path(path)
    if not img_path.is_file():
        raise FileNotFoundError(f"Image file not found: {img_path}")

    chosen_backend = _validate_backend(backend)
    if chosen_backend == "pillow":
        with Image.open(img_path) as pil_img:
            return pil_img.convert("RGB") if as_rgb else pil_img.copy()

    img = cv2.imread(str(img_path), cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Failed to decode image file: {img_path}")
    return cv2.cvtColor(img, cv2.COLOR_BGR2RGB) if as_rgb else img


def show_image(
    img: ImageType,
    title: str = DEFAULT_WINDOW_TITLE,
    wait_ms: int = 0,
    is_rgb: bool = True,
) -> None:
    """Display an image on screen using OpenCV or Pillow."""
    if img is None:
        raise ValueError("Input image cannot be None.")

    if isinstance(img, Image.Image):
        img.show(title=title)
        return

    if not isinstance(img, np.ndarray) or img.size == 0:
        raise ValueError("Input numpy image must be a non-empty ndarray.")

    display_img = img
    if is_rgb and img.ndim == 3 and img.shape[2] == 3:
        display_img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    cv2.imshow(title, display_img)
    cv2.waitKey(wait_ms)
    cv2.destroyAllWindows()


def save_image(
    img: ImageType,
    out_path: str | Path,
    img_format: str | None = None,
    backend: str = "opencv",
    is_rgb: bool = True,
) -> Path:
    """Save an image to disk in the requested format."""
    if img is None:
        raise ValueError("Input image cannot be None.")

    chosen_backend = _validate_backend(backend)
    target = _resolve_output_path(out_path, img_format)
    target.parent.mkdir(parents=True, exist_ok=True)

    if chosen_backend == "pillow":
        pil_img = img if isinstance(img, Image.Image) else Image.fromarray(img)
        if target.suffix.lower() in (".jpg", ".jpeg") and pil_img.mode != "RGB":
            pil_img = pil_img.convert("RGB")
        pil_img.save(target)
        return target

    arr = np.asarray(img)
    if arr.size == 0:
        raise ValueError("Input image array cannot be empty.")

    to_write = arr
    if is_rgb and arr.ndim == 3 and arr.shape[2] == 3:
        to_write = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)

    if not cv2.imwrite(str(target), to_write):
        raise IOError(f"Failed to write image to: {target}")
    return target

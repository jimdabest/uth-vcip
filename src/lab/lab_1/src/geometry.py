"""Image cropping and resizing operations for Lab 1."""

from __future__ import annotations

import cv2
import numpy as np

__all__ = ["crop_region", "resize_by_scale", "resize_fixed"]


def _validate_image(img: np.ndarray) -> np.ndarray:
    """Validate and return a non-empty grayscale or color image."""
    if not isinstance(img, np.ndarray):
        raise ValueError("Input image must be a numpy.ndarray.")
    if img.size == 0:
        raise ValueError("Input image cannot be empty.")
    if img.ndim not in (2, 3):
        raise ValueError(f"Expected a 2D or 3D image, got {img.ndim}D array.")
    if img.ndim == 3 and img.shape[2] not in (1, 3, 4):
        raise ValueError(f"Unsupported channel count: {img.shape[2]}.")
    return img


def _positive_integer(value: int, name: str) -> int:
    """Validate a positive integer image dimension."""
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
        raise ValueError(f"{name} must be a positive integer.")
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer.")
    return int(value)


def crop_region(
    img: np.ndarray, x: int, y: int, w: int, h: int
) -> np.ndarray:
    """Crop a ``w`` by ``h`` region whose top-left corner is ``(x, y)``."""
    arr = _validate_image(img)
    for name, value in (("x", x), ("y", y)):
        if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
            raise ValueError(f"{name} must be a non-negative integer.")
        if value < 0:
            raise ValueError(f"{name} must be a non-negative integer.")

    width = _positive_integer(w, "w")
    height = _positive_integer(h, "h")
    image_height, image_width = arr.shape[:2]
    if x + width > image_width or y + height > image_height:
        raise ValueError(
            "Crop region exceeds image bounds "
            f"(width={image_width}, height={image_height})."
        )

    return arr[y : y + height, x : x + width].copy()


def resize_by_scale(
    img: np.ndarray, scale_x: float, scale_y: float | None = None
) -> np.ndarray:
    """Resize an image proportionally or with separate horizontal/vertical scales."""
    arr = _validate_image(img)
    if scale_y is None:
        scale_y = scale_x

    scales = (("scale_x", scale_x), ("scale_y", scale_y))
    for name, scale in scales:
        if isinstance(scale, bool) or not isinstance(
            scale, (int, float, np.integer, np.floating)
        ):
            raise ValueError(f"{name} must be a finite positive number.")
        if not np.isfinite(scale) or scale <= 0:
            raise ValueError(f"{name} must be a finite positive number.")

    output_width = int(round(arr.shape[1] * float(scale_x)))
    output_height = int(round(arr.shape[0] * float(scale_y)))
    if output_width <= 0 or output_height <= 0:
        raise ValueError("Scale factors must produce positive image dimensions.")

    return cv2.resize(
        arr,
        (output_width, output_height),
        interpolation=cv2.INTER_LINEAR,
    )


def resize_fixed(img: np.ndarray, width: int, height: int) -> np.ndarray:
    """Resize an image to a fixed output width and height."""
    arr = _validate_image(img)
    output_width = _positive_integer(width, "width")
    output_height = _positive_integer(height, "height")
    return cv2.resize(
        arr,
        (output_width, output_height),
        interpolation=cv2.INTER_LINEAR,
    )

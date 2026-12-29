"""Point operations (brightness, contrast, negative, thresholding) for Lab 2."""

from __future__ import annotations

import cv2
import numpy as np

from src.lab.lab_2.config import (
    DEFAULT_BRIGHTNESS_DELTA,
    DEFAULT_CONTRAST_ALPHA,
    DEFAULT_THRESHOLD,
    PIXEL_MAX,
    PIXEL_MIN,
)


def _validate_image(img: np.ndarray) -> np.ndarray:
    """Validate that input is a non-empty 2D or 3D numpy image array."""
    if img is None or not isinstance(img, np.ndarray):
        raise ValueError("Input image must be a numpy.ndarray.")
    if img.size == 0:
        raise ValueError("Input image cannot be empty.")
    if img.ndim not in (2, 3):
        raise ValueError(f"Expected a 2D or 3D image, got {img.ndim}D array.")
    if img.ndim == 3 and img.shape[2] not in (1, 3, 4):
        raise ValueError(f"Unsupported channel count: {img.shape[2]}.")
    return img


def adjust_brightness(
    img: np.ndarray,
    delta: float = DEFAULT_BRIGHTNESS_DELTA,
) -> np.ndarray:
    """Adjust image brightness by adding a constant offset to every pixel."""
    arr = _validate_image(img)
    shifted = arr.astype(np.float32) + float(delta)
    return np.clip(shifted, PIXEL_MIN, PIXEL_MAX).astype(np.uint8)


def adjust_contrast(
    img: np.ndarray,
    alpha: float = DEFAULT_CONTRAST_ALPHA,
) -> np.ndarray:
    """Adjust image contrast by multiplying every pixel by a non-negative factor."""
    arr = _validate_image(img)
    if alpha < 0:
        raise ValueError(f"Contrast factor alpha must be non-negative, got {alpha}.")
    scaled = arr.astype(np.float32) * float(alpha)
    return np.clip(scaled, PIXEL_MIN, PIXEL_MAX).astype(np.uint8)


def negative_image(img: np.ndarray) -> np.ndarray:
    """Invert pixel intensities to produce a negative image."""
    arr = _validate_image(img)
    clipped = np.clip(arr.astype(np.float32), PIXEL_MIN, PIXEL_MAX)
    return (PIXEL_MAX - clipped).astype(np.uint8)


def threshold_binary(
    img: np.ndarray,
    thresh: int = DEFAULT_THRESHOLD,
) -> np.ndarray:
    """Convert an image to a 2D binary uint8 mask ({0, 255}) using a threshold."""
    arr = _validate_image(img)
    if not (PIXEL_MIN <= thresh <= PIXEL_MAX):
        raise ValueError(
            f"Threshold must be within [{PIXEL_MIN}, {PIXEL_MAX}], got {thresh}."
        )

    gray = arr
    if arr.ndim == 3:
        channels = arr.shape[2]
        if channels == 1:
            gray = arr[:, :, 0]
        elif channels == 3:
            gray = cv2.cvtColor(arr.astype(np.uint8), cv2.COLOR_RGB2GRAY)
        else:
            gray = cv2.cvtColor(arr.astype(np.uint8), cv2.COLOR_RGBA2GRAY)
    else:
        gray = arr.astype(np.uint8)

    _, binary = cv2.threshold(gray, thresh, PIXEL_MAX, cv2.THRESH_BINARY)
    return binary.astype(np.uint8)

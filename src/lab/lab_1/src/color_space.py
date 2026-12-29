"""Color space conversion utilities (RGB/BGR -> Grayscale, HSV, CIELAB) for Lab 1."""

from __future__ import annotations

import cv2
import numpy as np

__all__ = [
    "to_grayscale",
    "to_hsv",
    "to_lab",
    "convert_all_spaces",
]


def _validate_and_prepare(img: np.ndarray, is_rgb: bool) -> np.ndarray:
    """Validate an RGB/BGR uint8 image and return a contiguous copy.

    Args:
        img: Input color image as a 3D uint8 numpy array with shape (H, W, 3).
        is_rgb: True if input channel order is RGB; False if BGR.

    Returns:
        A contiguous uint8 copy of the input image so callers' arrays are never mutated.

    Raises:
        ValueError: If img is None, empty, does not have shape (H, W, 3), or is not uint8.
        TypeError: If img is not a numpy.ndarray or is_rgb is not a bool.
    """
    if not isinstance(is_rgb, bool):
        raise TypeError(f"is_rgb must be a bool, got {type(is_rgb).__name__}.")

    if img is None:
        raise ValueError("Input image cannot be None.")

    if not isinstance(img, np.ndarray):
        raise TypeError(
            f"Input image must be a numpy.ndarray, got {type(img).__name__}."
        )

    if img.size == 0:
        raise ValueError("Input image array cannot be empty.")

    if img.ndim != 3 or img.shape[2] != 3:
        raise ValueError(
            f"Expected a 3-channel color image with shape (H, W, 3), got shape {img.shape}."
        )

    if img.dtype != np.uint8:
        raise ValueError(
            f"Expected input image dtype uint8, got {img.dtype}."
        )

    return np.ascontiguousarray(img.copy())


def to_grayscale(img: np.ndarray, is_rgb: bool = True) -> np.ndarray:
    """Convert an RGB or BGR image to 2D uint8 Grayscale.

    Args:
        img: Input 3-channel uint8 color image with shape (H, W, 3).
        is_rgb: True if input channels are ordered as RGB (default); False for BGR.

    Returns:
        A new 2D uint8 numpy array with shape (H, W).
    """
    src = _validate_and_prepare(img, is_rgb=is_rgb)
    code = cv2.COLOR_RGB2GRAY if is_rgb else cv2.COLOR_BGR2GRAY
    return cv2.cvtColor(src, code)


def to_hsv(img: np.ndarray, is_rgb: bool = True) -> np.ndarray:
    """Convert an RGB or BGR image to uint8 HSV color space.

    Follows OpenCV 8-bit HSV ranges: H in [0, 179], S in [0, 255], V in [0, 255].

    Args:
        img: Input 3-channel uint8 color image with shape (H, W, 3).
        is_rgb: True if input channels are ordered as RGB (default); False for BGR.

    Returns:
        A new 3D uint8 numpy array with shape (H, W, 3) in HSV color space.
    """
    src = _validate_and_prepare(img, is_rgb=is_rgb)
    code = cv2.COLOR_RGB2HSV if is_rgb else cv2.COLOR_BGR2HSV
    return cv2.cvtColor(src, code)


def to_lab(img: np.ndarray, is_rgb: bool = True) -> np.ndarray:
    """Convert an RGB or BGR image to uint8 CIELAB (LAB) color space.

    Follows OpenCV 8-bit CIELAB scaling: L, a, b in [0, 255] with neutral a=b=128.

    Args:
        img: Input 3-channel uint8 color image with shape (H, W, 3).
        is_rgb: True if input channels are ordered as RGB (default); False for BGR.

    Returns:
        A new 3D uint8 numpy array with shape (H, W, 3) in CIELAB color space.
    """
    src = _validate_and_prepare(img, is_rgb=is_rgb)
    code = cv2.COLOR_RGB2LAB if is_rgb else cv2.COLOR_BGR2LAB
    return cv2.cvtColor(src, code)


def convert_all_spaces(img: np.ndarray, is_rgb: bool = True) -> dict[str, np.ndarray]:
    """Convert an RGB or BGR image to Grayscale, HSV, and CIELAB.

    Args:
        img: Input 3-channel uint8 color image with shape (H, W, 3).
        is_rgb: True if input channels are ordered as RGB (default); False for BGR.

    Returns:
        A dictionary with keys "grayscale", "hsv", and "lab" mapping to newly
        allocated uint8 numpy arrays.
    """
    src = _validate_and_prepare(img, is_rgb=is_rgb)
    return {
        "grayscale": to_grayscale(src, is_rgb=is_rgb),
        "hsv": to_hsv(src, is_rgb=is_rgb),
        "lab": to_lab(src, is_rgb=is_rgb),
    }

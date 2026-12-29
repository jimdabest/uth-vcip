"""Linear spatial filters (mean, Gaussian blur, and sharpening) for Lab 2."""

from __future__ import annotations

import math

import cv2
import numpy as np

from src.lab.lab_2.config import DEFAULT_KERNEL_SIZE

__all__ = [
    "mean_filter",
    "gaussian_filter",
    "sharpen_filter",
]


def _validate_image(img: np.ndarray) -> np.ndarray:
    """Validate an input uint8 2D or 3D image and return a contiguous copy.

    Args:
        img: Input uint8 numpy array with shape (H, W) or (H, W, C) where C in {1, 3, 4}.

    Returns:
        A contiguous uint8 copy of img so the caller's array is never mutated.

    Raises:
        ValueError: If img is None, not a numpy.ndarray, empty, invalid shape, or not uint8.
    """
    if img is None or not isinstance(img, np.ndarray):
        raise ValueError("Input image must be a numpy.ndarray.")
    if img.size == 0:
        raise ValueError("Input image cannot be empty.")
    if img.ndim not in (2, 3):
        raise ValueError(f"Expected a 2D or 3D image, got {img.ndim}D array.")
    if img.ndim == 3 and img.shape[2] not in (1, 3, 4):
        raise ValueError(
            f"Unsupported channel count: {img.shape[2]}. Expected 1, 3, or 4."
        )
    if img.dtype != np.uint8:
        raise ValueError(f"Expected input image dtype uint8, got {img.dtype}.")
    return np.ascontiguousarray(img.copy())


def _validate_ksize(ksize: int) -> int:
    """Validate that kernel size is a positive odd integer."""
    if isinstance(ksize, bool) or not isinstance(ksize, int):
        raise ValueError(
            f"Kernel size ksize must be a positive odd int, got {type(ksize).__name__}."
        )
    if ksize <= 0 or ksize % 2 == 0:
        raise ValueError(
            f"Kernel size ksize must be a positive odd integer, got {ksize}."
        )
    return ksize


def _validate_non_negative_float(value: float, name: str) -> float:
    """Validate that a numeric parameter is a finite non-negative number."""
    if isinstance(value, bool) or not isinstance(value, (int, float, np.floating, np.integer)):
        raise ValueError(
            f"Parameter '{name}' must be a non-negative real number, got {type(value).__name__}."
        )
    numeric = float(value)
    if not math.isfinite(numeric) or numeric < 0.0:
        raise ValueError(
            f"Parameter '{name}' must be a finite non-negative number, got {value}."
        )
    return numeric


def _restore_shape(output: np.ndarray, target_shape: tuple[int, ...]) -> np.ndarray:
    """Restore trailing singleton channel axis if OpenCV squeezed (H, W, 1) to (H, W)."""
    if output.shape != target_shape:
        return output.reshape(target_shape)
    return output


def mean_filter(
    img: np.ndarray,
    ksize: int = DEFAULT_KERNEL_SIZE,
) -> np.ndarray:
    """Smooth an image using a Mean (Box) linear filter.

    Args:
        img: Input uint8 image with shape (H, W) or (H, W, C).
        ksize: Positive odd kernel size (default: 3).

    Returns:
        Smoothed uint8 image with the same shape as img.
    """
    src = _validate_image(img)
    k = _validate_ksize(ksize)
    filtered = cv2.blur(src, (k, k))
    return _restore_shape(filtered, src.shape)


def gaussian_filter(
    img: np.ndarray,
    ksize: int = 5,
    sigma: float = 0.0,
) -> np.ndarray:
    """Smooth an image using a 2D Gaussian linear filter.

    Args:
        img: Input uint8 image with shape (H, W) or (H, W, C).
        ksize: Positive odd kernel size (default: 5).
        sigma: Gaussian standard deviation along X/Y; 0.0 lets OpenCV compute
            sigma from ksize automatically (default: 0.0).

    Returns:
        Smoothed uint8 image with the same shape as img.
    """
    src = _validate_image(img)
    k = _validate_ksize(ksize)
    sigma_val = _validate_non_negative_float(sigma, name="sigma")
    filtered = cv2.GaussianBlur(src, (k, k), sigmaX=sigma_val, sigmaY=sigma_val)
    return _restore_shape(filtered, src.shape)


def sharpen_filter(
    img: np.ndarray,
    strength: float = 1.0,
) -> np.ndarray:
    """Enhance edges using a 4-neighbor Laplacian sharpening kernel.

    Uses the unit-sum kernel::

        [[ 0,      -s,       0],
         [-s,   1 + 4*s,    -s],
         [ 0,      -s,       0]]

    where ``s = strength``. At ``strength=1.0`` this is the standard sharpening
    kernel ``[[0, -1, 0], [-1, 5, -1], [0, -1, 0]]``; at ``strength=0.0`` it is
    the identity kernel.

    Args:
        img: Input uint8 image with shape (H, W) or (H, W, C).
        strength: Non-negative sharpening strength (default: 1.0).

    Returns:
        Sharpened uint8 image with the same shape as img, saturated to [0, 255].
    """
    src = _validate_image(img)
    s = _validate_non_negative_float(strength, name="strength")
    kernel = np.array(
        [
            [0.0, -s, 0.0],
            [-s, 1.0 + 4.0 * s, -s],
            [0.0, -s, 0.0],
        ],
        dtype=np.float32,
    )
    filtered = cv2.filter2D(src, ddepth=-1, kernel=kernel)
    return _restore_shape(filtered, src.shape)

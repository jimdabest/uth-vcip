"""Unit tests for Lab 1 image geometry operations."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

_REPO_ROOT = Path(__file__).resolve().parents[5]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from src.lab.lab_1.src.geometry import crop_region, resize_by_scale, resize_fixed


@pytest.fixture
def sample_image() -> np.ndarray:
    """Create a deterministic 10x20 RGB image."""
    return np.arange(10 * 20 * 3, dtype=np.uint8).reshape(10, 20, 3)


@pytest.mark.parametrize(
    ("image", "shape"),
    [
        (np.zeros((10, 20), dtype=np.uint8), (10, 20)),
        (np.zeros((10, 20, 3), dtype=np.uint8), (10, 20, 3)),
    ],
)
def test_crop_region_shape_and_contents(image: np.ndarray, shape: tuple[int, ...]) -> None:
    cropped = crop_region(image, x=3, y=2, w=8, h=5)

    assert cropped.shape == (5, 8, *shape[2:])
    assert np.array_equal(cropped, image[2:7, 3:11])
    assert not np.shares_memory(cropped, image)


@pytest.mark.parametrize(
    ("x", "y", "w", "h"),
    [
        (-1, 0, 2, 2),
        (0, -1, 2, 2),
        (19, 0, 2, 2),
        (0, 9, 2, 2),
        (0, 0, 0, 2),
        (0, 0, 2, 0),
    ],
)
def test_crop_region_rejects_invalid_coordinates_and_dimensions(
    sample_image: np.ndarray, x: int, y: int, w: int, h: int
) -> None:
    with pytest.raises(ValueError):
        crop_region(sample_image, x, y, w, h)


@pytest.mark.parametrize(
    ("scale_x", "scale_y", "expected_shape"),
    [
        (0.5, None, (5, 10, 3)),
        (2, None, (20, 40, 3)),
        (0.5, 0.25, (2, 10, 3)),
    ],
)
def test_resize_by_scale_returns_expected_shape(
    sample_image: np.ndarray,
    scale_x: float,
    scale_y: float | None,
    expected_shape: tuple[int, int, int],
) -> None:
    original = sample_image.copy()

    resized = resize_by_scale(sample_image, scale_x, scale_y)

    assert resized.shape == expected_shape
    assert resized.dtype == sample_image.dtype
    assert np.array_equal(sample_image, original)


@pytest.mark.parametrize(
    "scale_x,scale_y",
    [(0, None), (-1, None), (1, 0), (np.inf, 1), (0.001, None)],
)
def test_resize_by_scale_rejects_invalid_scales(
    sample_image: np.ndarray, scale_x: float, scale_y: float | None
) -> None:
    with pytest.raises(ValueError):
        resize_by_scale(sample_image, scale_x, scale_y)


def test_resize_fixed_returns_expected_shape(sample_image: np.ndarray) -> None:
    resized = resize_fixed(sample_image, width=7, height=4)

    assert resized.shape == (4, 7, 3)
    assert resized.dtype == sample_image.dtype


@pytest.mark.parametrize(("width", "height"), [(0, 4), (7, 0), (-1, 3)])
def test_resize_fixed_rejects_non_positive_dimensions(
    sample_image: np.ndarray, width: int, height: int
) -> None:
    with pytest.raises(ValueError):
        resize_fixed(sample_image, width, height)

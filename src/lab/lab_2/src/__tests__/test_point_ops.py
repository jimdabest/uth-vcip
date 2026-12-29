"""Unit tests for Lab 2 point operations."""

import numpy as np
import pytest

from src.lab.lab_2.src.point_ops import (
    adjust_brightness,
    adjust_contrast,
    negative_image,
    threshold_binary,
)


@pytest.fixture
def sample_gray() -> np.ndarray:
    """Deterministic 2x4 grayscale test image."""
    return np.array(
        [
            [0, 50, 128, 200],
            [25, 100, 180, 255],
        ],
        dtype=np.uint8,
    )


@pytest.fixture
def sample_rgb() -> np.ndarray:
    """Deterministic 4x4 RGB test image."""
    img = np.zeros((4, 4, 3), dtype=np.uint8)
    img[:2, :] = [40, 80, 120]
    img[2:, :] = [200, 220, 240]
    return img


def test_adjust_brightness_increases_and_clips(sample_gray: np.ndarray) -> None:
    """Verify positive and negative brightness shifts clip safely to [0, 255]."""
    original = sample_gray.copy()
    brighter = adjust_brightness(sample_gray, delta=60)
    darker = adjust_brightness(sample_gray, delta=-60)

    assert np.array_equal(sample_gray, original)
    assert brighter.dtype == np.uint8
    assert brighter.shape == sample_gray.shape
    assert np.array_equal(
        brighter,
        np.array([[60, 110, 188, 255], [85, 160, 240, 255]], dtype=np.uint8),
    )
    assert np.array_equal(
        darker,
        np.array([[0, 0, 68, 140], [0, 40, 120, 195]], dtype=np.uint8),
    )


def test_adjust_contrast_scales_and_clips(sample_gray: np.ndarray) -> None:
    """Verify contrast scaling clips to [0, 255] and preserves input."""
    original = sample_gray.copy()
    high = adjust_contrast(sample_gray, alpha=2.0)
    low = adjust_contrast(sample_gray, alpha=0.5)

    assert np.array_equal(sample_gray, original)
    assert high.dtype == np.uint8
    assert np.array_equal(
        high,
        np.array([[0, 100, 255, 255], [50, 200, 255, 255]], dtype=np.uint8),
    )
    assert np.array_equal(
        low,
        np.array([[0, 25, 64, 100], [12, 50, 90, 127]], dtype=np.uint8),
    )


def test_adjust_contrast_rejects_negative_alpha(sample_gray: np.ndarray) -> None:
    """Verify negative alpha raises ValueError."""
    with pytest.raises(ValueError):
        adjust_contrast(sample_gray, alpha=-0.1)


def test_negative_image_inverts_pixels(sample_gray: np.ndarray) -> None:
    """Verify negative_image computes 255 - pixel and is self-inverse."""
    original = sample_gray.copy()
    neg = negative_image(sample_gray)

    assert np.array_equal(sample_gray, original)
    assert neg.dtype == np.uint8
    assert np.array_equal(neg, 255 - sample_gray)
    assert np.array_equal(negative_image(neg), sample_gray)


def test_threshold_binary_on_grayscale_and_rgb(
    sample_gray: np.ndarray, sample_rgb: np.ndarray
) -> None:
    """Verify threshold_binary returns a 2D {0, 255} mask for both gray and RGB."""
    bin_gray = threshold_binary(sample_gray, thresh=100)
    assert bin_gray.ndim == 2
    assert bin_gray.dtype == np.uint8
    assert set(np.unique(bin_gray)).issubset({0, 255})
    assert np.array_equal(
        bin_gray,
        np.array([[0, 0, 255, 255], [0, 0, 255, 255]], dtype=np.uint8),
    )

    bin_rgb = threshold_binary(sample_rgb, thresh=128)
    assert bin_rgb.shape == (4, 4)
    assert set(np.unique(bin_rgb)) == {0, 255}
    assert np.all(bin_rgb[:2, :] == 0)
    assert np.all(bin_rgb[2:, :] == 255)


def test_threshold_binary_rejects_out_of_range_thresh(sample_gray: np.ndarray) -> None:
    """Verify threshold outside [0, 255] raises ValueError."""
    with pytest.raises(ValueError):
        threshold_binary(sample_gray, thresh=-1)
    with pytest.raises(ValueError):
        threshold_binary(sample_gray, thresh=256)


@pytest.mark.parametrize(
    "bad_input",
    [
        None,
        np.array([], dtype=np.uint8),
        np.zeros((2, 2, 2, 2), dtype=np.uint8),
        np.zeros((4, 4, 5), dtype=np.uint8),
    ],
)
def test_point_ops_reject_invalid_images(bad_input: object) -> None:
    """Verify all point operations raise ValueError on invalid image inputs."""
    with pytest.raises(ValueError):
        adjust_brightness(bad_input)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        adjust_contrast(bad_input)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        negative_image(bad_input)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        threshold_binary(bad_input)  # type: ignore[arg-type]

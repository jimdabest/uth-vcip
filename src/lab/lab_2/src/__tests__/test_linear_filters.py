"""Unit tests for Lab 2 linear spatial filters (mean, Gaussian, sharpen)."""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Callable

import numpy as np
import pytest

_REPO_ROOT = Path(__file__).resolve().parents[5]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from src.lab.lab_2.src.linear_filters import (
    gaussian_filter,
    mean_filter,
    sharpen_filter,
)

ALL_FILTERS: tuple[Callable[..., np.ndarray], ...] = (
    mean_filter,
    gaussian_filter,
    sharpen_filter,
)


@pytest.fixture
def noisy_gray() -> np.ndarray:
    """Create a deterministic high-frequency 32x32 grayscale uint8 pattern."""
    y, x = np.indices((32, 32))
    checker = ((x + y) % 2) * 160 + 40
    return checker.astype(np.uint8)


@pytest.fixture
def noisy_rgb(noisy_gray: np.ndarray) -> np.ndarray:
    """Create a deterministic 32x32x3 RGB uint8 image with distinct channels."""
    img = np.stack(
        [
            noisy_gray,
            np.flip(noisy_gray, axis=1),
            np.full_like(noisy_gray, 120),
        ],
        axis=2,
    )
    return img.astype(np.uint8)


@pytest.fixture
def step_edge_gray() -> np.ndarray:
    """Create a 16x16 grayscale image with a soft step transition in the middle."""
    img = np.zeros((16, 16), dtype=np.uint8)
    img[:, :7] = 80
    img[:, 7:9] = 120
    img[:, 9:] = 160
    return img


@pytest.mark.parametrize("shape", [(16, 20), (16, 20, 1), (16, 20, 3), (16, 20, 4)])
def test_filters_preserve_shape_and_uint8_dtype(shape: tuple[int, ...]) -> None:
    """Verify all linear filters preserve exact shape and uint8 dtype."""
    rng = np.random.default_rng(42)
    img = rng.integers(0, 256, size=shape, dtype=np.uint8)

    for fn in ALL_FILTERS:
        out = fn(img)
        assert out.shape == shape
        assert out.dtype == np.uint8


def test_constant_image_unchanged_by_all_filters() -> None:
    """Verify unit-sum kernels keep a constant image identical."""
    const_gray = np.full((16, 16), 123, dtype=np.uint8)
    const_rgb = np.full((16, 16, 3), [50, 120, 200], dtype=np.uint8)

    for img in (const_gray, const_rgb):
        assert np.array_equal(mean_filter(img, ksize=5), img)
        assert np.array_equal(gaussian_filter(img, ksize=5, sigma=1.2), img)
        assert np.array_equal(sharpen_filter(img, strength=1.5), img)


def test_mean_filter_reduces_variance_and_matches_box_average(
    noisy_gray: np.ndarray, noisy_rgb: np.ndarray
) -> None:
    """Verify mean_filter smooths high-frequency patterns and matches exact average."""
    blur_3 = mean_filter(noisy_gray, ksize=3)
    blur_7 = mean_filter(noisy_gray, ksize=7)

    assert float(blur_3.std()) < float(noisy_gray.std())
    assert float(blur_7.std()) < float(blur_3.std())

    blur_rgb = mean_filter(noisy_rgb, ksize=5)
    assert blur_rgb.shape == noisy_rgb.shape
    assert blur_rgb.dtype == np.uint8
    assert float(blur_rgb[:, :, 0].std()) < float(noisy_rgb[:, :, 0].std())

    # Exact 3x3 mean check on center pixel
    patch = np.array(
        [
            [0, 30, 60],
            [90, 120, 150],
            [180, 210, 240],
        ],
        dtype=np.uint8,
    )
    out = mean_filter(patch, ksize=3)
    assert int(out[1, 1]) == 120


def test_gaussian_filter_reduces_variance_and_responds_to_ksize_and_sigma(
    noisy_gray: np.ndarray, noisy_rgb: np.ndarray
) -> None:
    """Verify gaussian_filter smooths images and scales smoothing with ksize/sigma."""
    blur_default = gaussian_filter(noisy_gray)
    blur_small = gaussian_filter(noisy_gray, ksize=3, sigma=0.5)
    blur_large = gaussian_filter(noisy_gray, ksize=9, sigma=2.5)

    assert float(blur_default.std()) < float(noisy_gray.std())
    assert float(blur_small.std()) < float(noisy_gray.std())
    assert float(blur_large.std()) < float(blur_small.std())

    blur_rgb = gaussian_filter(noisy_rgb, ksize=5, sigma=1.0)
    assert blur_rgb.shape == noisy_rgb.shape
    assert blur_rgb.dtype == np.uint8
    assert float(blur_rgb[:, :, 0].std()) < float(noisy_rgb[:, :, 0].std())


def test_ksize_one_acts_as_identity_for_blur_filters(noisy_gray: np.ndarray) -> None:
    """Verify ksize=1 is valid and leaves pixel values unchanged."""
    mean_id = mean_filter(noisy_gray, ksize=1)
    gauss_id = gaussian_filter(noisy_gray, ksize=1, sigma=0.0)

    assert np.array_equal(mean_id, noisy_gray)
    assert np.array_equal(gauss_id, noisy_gray)
    assert not np.shares_memory(noisy_gray, mean_id)
    assert not np.shares_memory(noisy_gray, gauss_id)


def test_sharpen_filter_enhances_edges_and_clips_safely(
    step_edge_gray: np.ndarray,
) -> None:
    """Verify sharpen_filter behavior for strength=0, exact kernel math, and clipping."""
    # strength=0.0 is identity
    identity = sharpen_filter(step_edge_gray, strength=0.0)
    assert np.array_equal(identity, step_edge_gray)

    # Exact Laplacian kernel check: center=100, 4-neighbors=80 -> 5*100 - 4*80 = 180
    patch = np.full((5, 5), 80, dtype=np.uint8)
    patch[2, 2] = 100
    sharp_patch = sharpen_filter(patch, strength=1.0)
    assert int(sharp_patch[2, 2]) == 180

    # Stronger strength increases local edge contrast
    sharp_1 = sharpen_filter(step_edge_gray, strength=1.0)
    sharp_2 = sharpen_filter(step_edge_gray, strength=2.0)
    orig_contrast = int(step_edge_gray[8, 9]) - int(step_edge_gray[8, 6])
    sharp_1_contrast = int(sharp_1[8, 9]) - int(sharp_1[8, 6])
    sharp_2_contrast = int(sharp_2[8, 9]) - int(sharp_2[8, 6])
    assert sharp_1_contrast > orig_contrast
    assert sharp_2_contrast >= sharp_1_contrast

    # High-contrast impulse clips cleanly to [0, 255] without uint8 wraparound
    extreme = np.zeros((5, 5), dtype=np.uint8)
    extreme[2, 2] = 255
    sharp_extreme = sharpen_filter(extreme, strength=2.0)
    assert sharp_extreme.dtype == np.uint8
    assert int(sharp_extreme[2, 2]) == 255
    assert int(sharp_extreme[2, 1]) == 0


def test_filters_do_not_mutate_input_image(noisy_rgb: np.ndarray) -> None:
    """Verify input array and non-contiguous views are never modified."""
    snapshot = noisy_rgb.copy()

    outputs = [
        mean_filter(noisy_rgb, ksize=3),
        gaussian_filter(noisy_rgb, ksize=5, sigma=1.0),
        sharpen_filter(noisy_rgb, strength=1.0),
    ]
    assert np.array_equal(noisy_rgb, snapshot)

    for out in outputs:
        assert not np.shares_memory(noisy_rgb, out)
        out.fill(0)

    assert np.array_equal(noisy_rgb, snapshot)

    # Non-contiguous reversed view
    view = noisy_rgb[:, ::-1, :]
    view_snapshot = view.copy()
    for fn in ALL_FILTERS:
        res = fn(view)
        assert res.shape == view.shape
        assert res.dtype == np.uint8
    assert np.array_equal(view, view_snapshot)


@pytest.mark.parametrize("blur_fn", (mean_filter, gaussian_filter))
@pytest.mark.parametrize("bad_ksize", [0, -1, -3, 2, 4, 6, 3.0, "3", True, False, None])
def test_blur_filters_reject_invalid_ksize(
    blur_fn: Callable[..., np.ndarray],
    noisy_gray: np.ndarray,
    bad_ksize: object,
) -> None:
    """Verify even, non-positive, or non-int ksize raises ValueError."""
    with pytest.raises(ValueError, match="ksize"):
        blur_fn(noisy_gray, ksize=bad_ksize)


@pytest.mark.parametrize(
    "bad_sigma", [-0.1, -5.0, math.nan, math.inf, -math.inf, True, "1.0", None]
)
def test_gaussian_filter_rejects_invalid_sigma(
    noisy_gray: np.ndarray, bad_sigma: object
) -> None:
    """Verify negative, non-finite, or non-numeric sigma raises ValueError."""
    with pytest.raises(ValueError, match="sigma"):
        gaussian_filter(noisy_gray, ksize=5, sigma=bad_sigma)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "bad_strength", [-0.1, -2.0, math.nan, math.inf, -math.inf, True, "1.0", None]
)
def test_sharpen_filter_rejects_invalid_strength(
    noisy_gray: np.ndarray, bad_strength: object
) -> None:
    """Verify negative, non-finite, or non-numeric strength raises ValueError."""
    with pytest.raises(ValueError, match="strength"):
        sharpen_filter(noisy_gray, strength=bad_strength)  # type: ignore[arg-type]


@pytest.mark.parametrize("filter_fn", ALL_FILTERS)
@pytest.mark.parametrize(
    "bad_img",
    [
        None,
        [[1, 2], [3, 4]],
        "not_an_image",
        np.array([], dtype=np.uint8),
        np.zeros((0, 8), dtype=np.uint8),
        np.zeros((10,), dtype=np.uint8),
        np.zeros((1, 8, 8, 3), dtype=np.uint8),
        np.zeros((8, 8, 2), dtype=np.uint8),
        np.zeros((8, 8, 5), dtype=np.uint8),
        np.zeros((8, 8), dtype=np.float32),
        np.zeros((8, 8, 3), dtype=np.float64),
        np.zeros((8, 8), dtype=np.int32),
        np.zeros((8, 8), dtype=np.uint16),
    ],
)
def test_filters_reject_invalid_images(
    filter_fn: Callable[..., np.ndarray], bad_img: object
) -> None:
    """Verify all filters raise ValueError on invalid image inputs."""
    with pytest.raises(ValueError):
        filter_fn(bad_img)  # type: ignore[arg-type]

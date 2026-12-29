"""Unit tests for Lab 1 color space conversion utilities."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Callable

import numpy as np
import pytest

_REPO_ROOT = Path(__file__).resolve().parents[5]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from src.lab.lab_1.src.color_space import (
    convert_all_spaces,
    to_grayscale,
    to_hsv,
    to_lab,
)

ALL_CONVERTERS: tuple[Callable[..., object], ...] = (
    to_grayscale,
    to_hsv,
    to_lab,
    convert_all_spaces,
)


@pytest.fixture
def sample_rgb() -> np.ndarray:
    """Create a deterministic 16x48 RGB uint8 image with R, G, B vertical bands."""
    img = np.zeros((16, 48, 3), dtype=np.uint8)
    img[:, :16] = [255, 0, 0]
    img[:, 16:32] = [0, 255, 0]
    img[:, 32:] = [0, 0, 255]
    return img


@pytest.fixture
def color_patches_rgb() -> np.ndarray:
    """Create a 1x6 RGB uint8 strip: black, white, red, green, blue, yellow."""
    return np.array(
        [[
            [0, 0, 0],
            [255, 255, 255],
            [255, 0, 0],
            [0, 255, 0],
            [0, 0, 255],
            [255, 255, 0],
        ]],
        dtype=np.uint8,
    )


def test_to_grayscale_shape_dtype_and_values(color_patches_rgb: np.ndarray) -> None:
    """Verify to_grayscale produces 2D uint8 output with expected luminance values."""
    gray = to_grayscale(color_patches_rgb, is_rgb=True)

    assert gray.shape == (1, 6)
    assert gray.ndim == 2
    assert gray.dtype == np.uint8
    assert gray[0, 0] == 0
    assert gray[0, 1] == 255
    assert gray[0, 2] == 76
    assert gray[0, 3] == 150
    assert gray[0, 4] == 29


def test_to_grayscale_respects_rgb_vs_bgr_order() -> None:
    """Verify RGB and BGR channel orders yield distinct luminance for pure red/blue."""
    pixel = np.array([[[255, 0, 0]]], dtype=np.uint8)

    gray_as_rgb = to_grayscale(pixel, is_rgb=True)
    gray_as_bgr = to_grayscale(pixel, is_rgb=False)

    assert gray_as_rgb[0, 0] == 76
    assert gray_as_bgr[0, 0] == 29
    assert gray_as_rgb[0, 0] != gray_as_bgr[0, 0]


def test_to_hsv_shape_dtype_ranges_and_primary_colors(
    color_patches_rgb: np.ndarray,
) -> None:
    """Verify to_hsv returns 3D uint8 array in OpenCV HSV ranges with expected values."""
    hsv = to_hsv(color_patches_rgb, is_rgb=True)

    assert hsv.shape == color_patches_rgb.shape
    assert hsv.dtype == np.uint8
    assert int(hsv[:, :, 0].max()) <= 179
    assert int(hsv[:, :, 1].max()) <= 255
    assert int(hsv[:, :, 2].max()) <= 255

    assert np.array_equal(hsv[0, 0], [0, 0, 0])
    assert np.array_equal(hsv[0, 1], [0, 0, 255])
    assert np.array_equal(hsv[0, 2], [0, 255, 255])
    assert np.array_equal(hsv[0, 3], [60, 255, 255])
    assert np.array_equal(hsv[0, 4], [120, 255, 255])
    assert np.array_equal(hsv[0, 5], [30, 255, 255])


def test_to_lab_shape_dtype_and_channel_semantics(
    color_patches_rgb: np.ndarray,
) -> None:
    """Verify to_lab returns 3D uint8 CIELAB array with expected L, a, b semantics."""
    lab = to_lab(color_patches_rgb, is_rgb=True)

    assert lab.shape == color_patches_rgb.shape
    assert lab.dtype == np.uint8

    # Black and white have neutral chroma (a=128, b=128) and extreme lightness
    assert np.array_equal(lab[0, 0], [0, 128, 128])
    assert np.array_equal(lab[0, 1], [255, 128, 128])

    # Red has a > 128, green has a < 128, blue has b < 128, yellow has b > 128
    assert int(lab[0, 2, 1]) > 128
    assert int(lab[0, 3, 1]) < 128
    assert int(lab[0, 4, 2]) < 128
    assert int(lab[0, 5, 2]) > 128


def test_rgb_and_bgr_inputs_produce_identical_outputs(sample_rgb: np.ndarray) -> None:
    """Verify RGB input (is_rgb=True) matches its BGR view (is_rgb=False) identically."""
    sample_bgr_view = sample_rgb[:, :, ::-1]

    assert np.array_equal(
        to_grayscale(sample_rgb, is_rgb=True),
        to_grayscale(sample_bgr_view, is_rgb=False),
    )
    assert np.array_equal(
        to_hsv(sample_rgb, is_rgb=True),
        to_hsv(sample_bgr_view, is_rgb=False),
    )
    assert np.array_equal(
        to_lab(sample_rgb, is_rgb=True),
        to_lab(sample_bgr_view, is_rgb=False),
    )

    all_rgb = convert_all_spaces(sample_rgb, is_rgb=True)
    all_bgr = convert_all_spaces(sample_bgr_view, is_rgb=False)
    assert set(all_rgb.keys()) == {"grayscale", "hsv", "lab"}
    for key in ("grayscale", "hsv", "lab"):
        assert np.array_equal(all_rgb[key], all_bgr[key])


def test_convert_all_spaces_returns_expected_dict(sample_rgb: np.ndarray) -> None:
    """Verify convert_all_spaces returns dict matching individual converter functions."""
    result = convert_all_spaces(sample_rgb)

    assert isinstance(result, dict)
    assert set(result.keys()) == {"grayscale", "hsv", "lab"}
    assert result["grayscale"].shape == (16, 48)
    assert result["hsv"].shape == (16, 48, 3)
    assert result["lab"].shape == (16, 48, 3)
    assert all(arr.dtype == np.uint8 for arr in result.values())

    assert np.array_equal(result["grayscale"], to_grayscale(sample_rgb))
    assert np.array_equal(result["hsv"], to_hsv(sample_rgb))
    assert np.array_equal(result["lab"], to_lab(sample_rgb))


def test_converters_do_not_mutate_input_image(sample_rgb: np.ndarray) -> None:
    """Verify input image is never modified and outputs do not share input memory."""
    original_snapshot = sample_rgb.copy()

    gray = to_grayscale(sample_rgb)
    hsv = to_hsv(sample_rgb)
    lab = to_lab(sample_rgb)
    all_spaces = convert_all_spaces(sample_rgb)

    assert np.array_equal(sample_rgb, original_snapshot)

    outputs = [gray, hsv, lab, *all_spaces.values()]
    for out in outputs:
        assert not np.shares_memory(sample_rgb, out)
        out.fill(0)

    assert np.array_equal(sample_rgb, original_snapshot)


@pytest.mark.parametrize("converter", ALL_CONVERTERS)
def test_none_input_raises_value_error(converter: Callable[..., object]) -> None:
    """Verify None input raises ValueError."""
    with pytest.raises(ValueError, match="None"):
        converter(None)


@pytest.mark.parametrize("converter", ALL_CONVERTERS)
@pytest.mark.parametrize("bad_type", [[[255, 0, 0]], "not_an_image", 123])
def test_non_ndarray_input_raises_type_error(
    converter: Callable[..., object], bad_type: object
) -> None:
    """Verify non-numpy inputs raise TypeError."""
    with pytest.raises(TypeError, match="numpy.ndarray"):
        converter(bad_type)


@pytest.mark.parametrize("converter", ALL_CONVERTERS)
@pytest.mark.parametrize(
    "empty_arr",
    [
        np.array([], dtype=np.uint8),
        np.zeros((0, 10, 3), dtype=np.uint8),
        np.zeros((10, 0, 3), dtype=np.uint8),
    ],
)
def test_empty_array_raises_value_error(
    converter: Callable[..., object], empty_arr: np.ndarray
) -> None:
    """Verify empty numpy arrays raise ValueError."""
    with pytest.raises(ValueError, match="empty"):
        converter(empty_arr)


@pytest.mark.parametrize("converter", ALL_CONVERTERS)
@pytest.mark.parametrize(
    "bad_shape",
    [
        (10,),
        (16, 16),
        (16, 16, 1),
        (16, 16, 4),
        (1, 16, 16, 3),
    ],
)
def test_invalid_shape_raises_value_error(
    converter: Callable[..., object], bad_shape: tuple[int, ...]
) -> None:
    """Verify arrays not shaped (H, W, 3) raise ValueError."""
    bad_img = np.zeros(bad_shape, dtype=np.uint8)
    with pytest.raises(ValueError, match=r"\(H, W, 3\)"):
        converter(bad_img)


@pytest.mark.parametrize("converter", ALL_CONVERTERS)
@pytest.mark.parametrize("bad_dtype", [np.float32, np.float64, np.int32, np.uint16])
def test_invalid_dtype_raises_value_error(
    converter: Callable[..., object], bad_dtype: np.dtype
) -> None:
    """Verify non-uint8 arrays raise ValueError."""
    bad_img = np.zeros((8, 8, 3), dtype=bad_dtype)
    with pytest.raises(ValueError, match="uint8"):
        converter(bad_img)


@pytest.mark.parametrize("converter", ALL_CONVERTERS)
@pytest.mark.parametrize("bad_flag", ["RGB", 1, None])
def test_invalid_is_rgb_flag_raises_type_error(
    converter: Callable[..., object], sample_rgb: np.ndarray, bad_flag: object
) -> None:
    """Verify non-bool is_rgb values raise TypeError."""
    with pytest.raises(TypeError, match="is_rgb"):
        converter(sample_rgb, is_rgb=bad_flag)

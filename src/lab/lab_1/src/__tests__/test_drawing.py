import numpy as np
import pytest

from src.lab.lab_1.src.drawing import (
    draw_circle,
    draw_demo_canvas,
    draw_line,
    draw_rectangle,
    draw_text,
)


@pytest.fixture
def blank_image() -> np.ndarray:
    """Tạo ảnh nền đen kích thước 300x400, 3 kênh BGR, kiểu uint8."""
    return np.zeros((300, 400, 3), dtype=np.uint8)


def test_draw_line(blank_image: np.ndarray) -> None:
    original = blank_image.copy()
    result = draw_line(
        blank_image,
        pt1=(10, 50),
        pt2=(200, 50),
        color=(255, 0, 0),
        thickness=2,
    )

    assert result.shape == original.shape
    assert result.dtype == original.dtype
    assert np.array_equal(blank_image, original), "Ảnh đầu vào không được phép biến đổi"
    assert not np.array_equal(result, original), "Đường thẳng phải làm thay đổi pixel"
    assert np.array_equal(result[50, 100], np.array([255, 0, 0], dtype=np.uint8))


def test_draw_circle(blank_image: np.ndarray) -> None:
    original = blank_image.copy()
    center = (200, 150)
    radius = 40
    result = draw_circle(
        blank_image,
        center=center,
        radius=radius,
        color=(0, 255, 0),
        thickness=2,
    )

    assert result.shape == original.shape
    assert result.dtype == original.dtype
    assert np.array_equal(blank_image, original), "Ảnh đầu vào không được phép biến đổi"
    assert not np.array_equal(result, original), "Hình tròn phải làm thay đổi pixel"
    # Kiểm tra một điểm nằm trên viền phải của hình tròn (x = center_x + radius, y = center_y)
    assert np.array_equal(result[150, 240], np.array([0, 255, 0], dtype=np.uint8))


def test_draw_rectangle(blank_image: np.ndarray) -> None:
    original = blank_image.copy()
    result = draw_rectangle(
        blank_image,
        pt1=(50, 50),
        pt2=(150, 120),
        color=(0, 0, 255),
        thickness=2,
    )

    assert result.shape == original.shape
    assert result.dtype == original.dtype
    assert np.array_equal(blank_image, original), "Ảnh đầu vào không được phép biến đổi"
    assert not np.array_equal(result, original), "Hình chữ nhật phải làm thay đổi pixel"
    # Kiểm tra một điểm nằm trên cạnh trên của hình chữ nhật
    assert np.array_equal(result[50, 100], np.array([0, 0, 255], dtype=np.uint8))


def test_draw_text(blank_image: np.ndarray) -> None:
    original = blank_image.copy()
    result = draw_text(
        blank_image,
        text="Hello CV",
        org=(30, 150),
        font_scale=1.0,
        color=(255, 255, 255),
        thickness=2,
    )

    assert result.shape == original.shape
    assert result.dtype == original.dtype
    assert np.array_equal(blank_image, original), "Ảnh đầu vào không được phép biến đổi"
    # Kiểm tra vùng chứa văn bản (y từ 110 đến 160, x từ 25 đến 250) có pixel khác 0
    text_region = result[110:160, 25:250]
    assert np.any(text_region > 0), "Vùng chứa văn bản phải có sự thay đổi pixel"


def test_draw_demo_canvas(blank_image: np.ndarray) -> None:
    original = blank_image.copy()
    result = draw_demo_canvas(blank_image)

    assert result.shape == original.shape
    assert result.dtype == original.dtype
    assert np.array_equal(blank_image, original), "Ảnh đầu vào không được phép biến đổi"
    assert np.any(result > 0), "Demo canvas phải chứa các hình và văn bản đã vẽ"
"""Integration test cho toàn bộ luồng xử lý của Lab 1.

Luồng kiểm thử: load_image -> color_space -> geometry -> drawing -> save_image
Mọi file sinh ra đều nằm trong thư mục tạm `tmp_path` của pytest.
"""

import numpy as np
import pytest

from src.lab.lab_1.config import RAW_DATA_DIR
from src.lab.lab_1.src.color_space import convert_all_spaces, to_grayscale
from src.lab.lab_1.src.drawing import draw_demo_canvas
from src.lab.lab_1.src.geometry import crop_region, resize_by_scale, resize_fixed
from src.lab.lab_1.src.io_utils import load_image, save_image


@pytest.fixture
def sample_image_path(tmp_path):
    """Tạo ảnh màu RGB 100x150 (nửa trái đỏ, nửa phải xanh lá) và lưu vào tmp_path."""
    img = np.zeros((100, 150, 3), dtype=np.uint8)
    img[:, :75] = [255, 0, 0]
    img[:, 75:] = [0, 255, 0]
    return save_image(img, tmp_path / "input.png")


def test_lab1_full_pipeline(sample_image_path, tmp_path):
    # Bước 1: Đọc ảnh
    img = load_image(sample_image_path)
    assert img.shape == (100, 150, 3)
    assert img.dtype == np.uint8

    # Bước 2: Chuyển đổi không gian màu
    spaces = convert_all_spaces(img)
    assert spaces["grayscale"].shape == (100, 150)
    assert spaces["hsv"].shape == (100, 150, 3)
    assert spaces["lab"].shape == (100, 150, 3)

    # Bước 3: Cắt và thay đổi kích thước
    cropped = crop_region(img, x=10, y=10, w=100, h=80)
    assert cropped.shape == (80, 100, 3)

    half = resize_by_scale(cropped, scale_x=0.5)
    assert half.shape == (40, 50, 3)

    resized = resize_fixed(half, width=200, height=160)
    assert resized.shape == (160, 200, 3)

    # Bước 4: Vẽ hình và chữ (ảnh đầu vào không được thay đổi)
    before = resized.copy()
    drawn = draw_demo_canvas(resized)
    assert np.array_equal(resized, before)
    assert not np.array_equal(drawn, resized)

    # Bước 5: Lưu ảnh kết quả rồi đọc lại để kiểm tra
    out_path = save_image(drawn, tmp_path / "output.png")
    assert out_path.exists()

    reloaded = load_image(out_path)
    assert np.array_equal(reloaded, drawn)


def test_lab1_grayscale_pipeline(sample_image_path, tmp_path):
    img = load_image(sample_image_path)

    gray = to_grayscale(img)
    gray_cropped = crop_region(gray, x=0, y=0, w=50, h=50)
    assert gray_cropped.shape == (50, 50)

    out_path = save_image(gray_cropped, tmp_path / "gray.png", is_rgb=False)
    assert out_path.exists()

    reloaded = load_image(out_path)
    assert reloaded.shape[:2] == (50, 50)


def test_lab1_cannot_save_into_raw_data(sample_image_path):
    img = load_image(sample_image_path)
    drawn = draw_demo_canvas(img)

    with pytest.raises(PermissionError):
        save_image(drawn, RAW_DATA_DIR / "khong_duoc_ghi.png")

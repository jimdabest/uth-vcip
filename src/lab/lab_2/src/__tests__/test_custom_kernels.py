import numpy as np
import pytest

from src.lab.lab_2.src.custom_kernels import CUSTOM_KERNELS, apply_custom_kernel


@pytest.fixture
def sample_image() -> np.ndarray:
    """Tạo ảnh màu ngẫu nhiên cố định seed kích thước 100x120x3, uint8."""
    rng = np.random.default_rng(42)
    return rng.integers(0, 256, size=(100, 120, 3), dtype=np.uint8)


def test_custom_kernels_collection_size() -> None:
    assert len(CUSTOM_KERNELS) >= 4
    assert "identity" in CUSTOM_KERNELS


def test_identity_kernel_preserves_image(sample_image: np.ndarray) -> None:
    original = sample_image.copy()
    result = apply_custom_kernel(sample_image, CUSTOM_KERNELS["identity"])

    assert result.shape == original.shape
    assert result.dtype == np.uint8
    assert np.array_equal(sample_image, original), "Ảnh gốc không được phép thay đổi"
    assert np.array_equal(result, original), "Kernel identity phải giữ nguyên ảnh"


@pytest.mark.parametrize("kernel_name", list(CUSTOM_KERNELS.keys()))
def test_all_effect_kernels_shape_and_dtype(
    sample_image: np.ndarray, kernel_name: str
) -> None:
    original = sample_image.copy()
    kernel = CUSTOM_KERNELS[kernel_name]
    result = apply_custom_kernel(sample_image, kernel)

    assert result.shape == original.shape
    assert result.dtype == np.uint8
    assert np.array_equal(sample_image, original), "Ảnh gốc không được phép thay đổi"


def test_invalid_kernel_raises_value_error(sample_image: np.ndarray) -> None:
    # Không phải mảng 2D (1D và 3D)
    with pytest.raises(ValueError):
        apply_custom_kernel(sample_image, np.array([1, 2, 3], dtype=np.float32))
    with pytest.raises(ValueError):
        apply_custom_kernel(sample_image, np.ones((3, 3, 1), dtype=np.float32))

    # Kích thước nhỏ hơn 3x3
    with pytest.raises(ValueError):
        apply_custom_kernel(sample_image, np.ones((1, 1), dtype=np.float32))

    # Kích thước chẵn
    with pytest.raises(ValueError):
        apply_custom_kernel(sample_image, np.ones((2, 2), dtype=np.float32))
    with pytest.raises(ValueError):
        apply_custom_kernel(sample_image, np.ones((4, 3), dtype=np.float32))
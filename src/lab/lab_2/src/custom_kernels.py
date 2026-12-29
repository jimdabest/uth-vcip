import cv2
import numpy as np

# Bộ sưu tập các kernel mẫu 2D kích thước lẻ >= 3x3
CUSTOM_KERNELS: dict[str, np.ndarray] = {
    "identity": np.array(
        [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0],
        ],
        dtype=np.float32,
    ),
    "emboss": np.array(
        [
            [-2, -1, 0],
            [-1, 1, 1],
            [0, 1, 2],
        ],
        dtype=np.float32,
    ),
    "outline": np.array(
        [
            [-1, -1, -1],
            [-1, 8, -1],
            [-1, -1, -1],
        ],
        dtype=np.float32,
    ),
    "edge_enhance": np.array(
        [
            [0, -1, 0],
            [-1, 5, -1],
            [0, -1, 0],
        ],
        dtype=np.float32,
    ),
    "motion_blur": (
        np.array(
            [
                [1, 0, 0, 0, 0],
                [0, 1, 0, 0, 0],
                [0, 0, 1, 0, 0],
                [0, 0, 0, 1, 0],
                [0, 0, 0, 0, 1],
            ],
            dtype=np.float32,
        )
        / 5.0
    ),
}


def apply_custom_kernel(img: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    """Áp dụng kernel 2D tùy chỉnh lên ảnh bằng cv2.filter2D.

    Args:
        img: Ảnh đầu vào (numpy.ndarray).
        kernel: Ma trận kernel 2D có kích thước mỗi chiều lẻ và >= 3.

    Returns:
        Bản sao của ảnh sau khi tích chập, được clip về khoảng [0, 255] kiểu uint8.

    Raises:
        ValueError: Nếu kernel không phải mảng 2D, kích thước < 3 hoặc là số chẵn.
    """
    kernel_arr = np.asarray(kernel, dtype=np.float32)

    if kernel_arr.ndim != 2:
        raise ValueError(f"Kernel phải là mảng 2D, nhận được {kernel_arr.ndim}D.")

    k_h, k_w = kernel_arr.shape
    if k_h < 3 or k_w < 3:
        raise ValueError(
            f"Kích thước kernel phải >= 3x3, nhận được ({k_h}, {k_w})."
        )
    if k_h % 2 == 0 or k_w % 2 == 0:
        raise ValueError(
            f"Kích thước kernel phải là số lẻ ở cả hai chiều, nhận được ({k_h}, {k_w})."
        )

    # Dùng CV_32F để tránh tràn số khi nhân cộng dồn, sau đó clip về [0, 255] và ép uint8
    filtered = cv2.filter2D(img.copy(), cv2.CV_32F, kernel_arr)
    clipped = np.clip(filtered, 0, 255).astype(np.uint8)
    return clipped
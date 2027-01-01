import cv2
import numpy as np


def draw_line(
    img: np.ndarray,
    pt1: tuple[int, int],
    pt2: tuple[int, int],
    color: tuple[int, int, int] = (255, 0, 0),
    thickness: int = 2,
) -> np.ndarray:
    """Vẽ một đường thẳng lên bản sao của ảnh.

    Args:
        img: Ảnh đầu vào (numpy.ndarray).
        pt1: Tọa độ điểm bắt đầu (x1, y1).
        pt2: Tọa độ điểm kết thúc (x2, y2).
        color: Màu sắc theo chuẩn BGR (mặc định xanh dương).
        thickness: Độ dày đường thẳng.

    Returns:
        Bản sao của ảnh đã được vẽ đường thẳng.
    """
    canvas = img.copy()
    cv2.line(canvas, pt1, pt2, color, thickness)
    return canvas


def draw_circle(
    img: np.ndarray,
    center: tuple[int, int],
    radius: int,
    color: tuple[int, int, int] = (0, 255, 0),
    thickness: int = 2,
) -> np.ndarray:
    """Vẽ một hình tròn lên bản sao của ảnh.

    Args:
        img: Ảnh đầu vào (numpy.ndarray).
        center: Tọa độ tâm hình tròn (x, y).
        radius: Bán kính hình tròn.
        color: Màu sắc theo chuẩn BGR (mặc định xanh lá).
        thickness: Độ dày viền (dùng -1 để tô đặc).

    Returns:
        Bản sao của ảnh đã được vẽ hình tròn.
    """
    canvas = img.copy()
    cv2.circle(canvas, center, radius, color, thickness)
    return canvas


def draw_rectangle(
    img: np.ndarray,
    pt1: tuple[int, int],
    pt2: tuple[int, int],
    color: tuple[int, int, int] = (0, 0, 255),
    thickness: int = 2,
) -> np.ndarray:
    """Vẽ một hình chữ nhật lên bản sao của ảnh.

    Args:
        img: Ảnh đầu vào (numpy.ndarray).
        pt1: Tọa độ góc trên bên trái (x1, y1).
        pt2: Tọa độ góc dưới bên phải (x2, y2).
        color: Màu sắc theo chuẩn BGR (mặc định đỏ).
        thickness: Độ dày viền (dùng -1 để tô đặc).

    Returns:
        Bản sao của ảnh đã được vẽ hình chữ nhật.
    """
    canvas = img.copy()
    cv2.rectangle(canvas, pt1, pt2, color, thickness)
    return canvas


def draw_text(
    img: np.ndarray,
    text: str,
    org: tuple[int, int],
    font_scale: float = 1.0,
    color: tuple[int, int, int] = (255, 255, 255),
    thickness: int = 2,
) -> np.ndarray:
    """Thêm văn bản lên bản sao của ảnh.

    Args:
        img: Ảnh đầu vào (numpy.ndarray).
        text: Nội dung chuỗi văn bản cần hiển thị.
        org: Tọa độ góc dưới bên trái của chuỗi văn bản (x, y).
        font_scale: Hệ số tỷ lệ kích thước chữ.
        color: Màu sắc theo chuẩn BGR (mặc định trắng).
        thickness: Độ dày nét chữ.

    Returns:
        Bản sao của ảnh đã được thêm văn bản.
    """
    canvas = img.copy()
    cv2.putText(
        canvas,
        text,
        org,
        cv2.FONT_HERSHEY_SIMPLEX,
        font_scale,
        color,
        thickness,
        cv2.LINE_AA,
    )
    return canvas


def draw_demo_canvas(img: np.ndarray) -> np.ndarray:
    """Tổng hợp vẽ minh họa các hình cơ bản và văn bản lên bản sao của ảnh.

    Args:
        img: Ảnh đầu vào (numpy.ndarray).

    Returns:
        Bản sao của ảnh đã chứa đường thẳng, hình tròn, hình chữ nhật và văn bản.
    """
    h, w = img.shape[:2]
    canvas = img.copy()

    # Tính toán tọa độ tương đối theo kích thước ảnh để không bị vượt khung
    canvas = draw_line(
        canvas,
        pt1=(int(w * 0.1), int(h * 0.15)),
        pt2=(int(w * 0.9), int(h * 0.15)),
        color=(255, 0, 0),
        thickness=2,
    )
    canvas = draw_rectangle(
        canvas,
        pt1=(int(w * 0.1), int(h * 0.25)),
        pt2=(int(w * 0.45), int(h * 0.65)),
        color=(0, 0, 255),
        thickness=2,
    )
    canvas = draw_circle(
        canvas,
        center=(int(w * 0.72), int(h * 0.45)),
        radius=max(10, int(min(w, h) * 0.15)),
        color=(0, 255, 0),
        thickness=2,
    )
    canvas = draw_text(
        canvas,
        text="Lab 1: Drawing",
        org=(int(w * 0.1), int(h * 0.85)),
        font_scale=max(0.5, min(w, h) / 300.0),
        color=(255, 255, 0),
        thickness=2,
    )
    return canvas
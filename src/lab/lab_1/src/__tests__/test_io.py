"""Unit tests for Lab 1 environment check and image I/O utilities."""

from pathlib import Path
from unittest.mock import MagicMock

import cv2
import numpy as np
import pytest
from PIL import Image

from src.lab.lab_1.config import RAW_DATA_DIR
from src.lab.lab_1.src.io_utils import check_env, load_image, save_image, show_image


@pytest.fixture
def sample_rgb() -> np.ndarray:
    """Create a deterministic 32x48 RGB test image."""
    img = np.zeros((32, 48, 3), dtype=np.uint8)
    img[:, :16] = [255, 0, 0]
    img[:, 16:32] = [0, 255, 0]
    img[:, 32:] = [0, 0, 255]
    return img


def test_check_env_returns_versions() -> None:
    """Verify check_env reports non-empty OpenCV and Pillow versions."""
    versions = check_env()
    assert set(versions.keys()) == {"opencv", "pillow"}
    assert isinstance(versions["opencv"], str) and versions["opencv"]
    assert isinstance(versions["pillow"], str) and versions["pillow"]


def test_load_and_save_opencv_formats(tmp_path: Path, sample_rgb: np.ndarray) -> None:
    """Verify saving and loading images across multiple formats with OpenCV."""
    src_path = tmp_path / "input.png"
    save_image(sample_rgb, src_path, backend="opencv")
    loaded_rgb = load_image(src_path, backend="opencv", as_rgb=True)

    assert isinstance(loaded_rgb, np.ndarray)
    assert loaded_rgb.shape == (32, 48, 3)
    assert np.array_equal(loaded_rgb, sample_rgb)

    for fmt in ("jpg", ".webp", ".bmp"):
        out_path = save_image(loaded_rgb, tmp_path / "converted", img_format=fmt)
        assert out_path.is_file()
        assert out_path.suffix == (fmt if fmt.startswith(".") else f".{fmt}")
        reloaded = load_image(out_path, backend="opencv")
        assert reloaded.shape == (32, 48, 3)


def test_load_and_save_pillow(tmp_path: Path, sample_rgb: np.ndarray) -> None:
    """Verify saving and loading images with Pillow backend."""
    out_path = tmp_path / "pil_out.png"
    saved = save_image(sample_rgb, out_path, backend="pillow")
    assert saved.is_file()

    loaded_pil = load_image(saved, backend="pillow")
    assert isinstance(loaded_pil, Image.Image)
    assert loaded_pil.size == (48, 32)
    assert loaded_pil.mode == "RGB"


def test_load_image_missing_file_raises(tmp_path: Path) -> None:
    """Verify FileNotFoundError is raised when the file does not exist."""
    with pytest.raises(FileNotFoundError):
        load_image(tmp_path / "does_not_exist.png")


def test_load_image_corrupt_file_raises(tmp_path: Path) -> None:
    """Verify ValueError is raised when OpenCV cannot decode a file."""
    bad_file = tmp_path / "corrupt.png"
    bad_file.write_text("not an image", encoding="utf-8")
    with pytest.raises(ValueError):
        load_image(bad_file, backend="opencv")


def test_invalid_backend_raises(tmp_path: Path, sample_rgb: np.ndarray) -> None:
    """Verify ValueError is raised for an unsupported backend."""
    src_path = tmp_path / "valid.png"
    save_image(sample_rgb, src_path)

    with pytest.raises(ValueError):
        load_image(src_path, backend="unknown")
    with pytest.raises(ValueError):
        save_image(sample_rgb, tmp_path / "out.png", backend="unknown")


def test_save_image_rejects_unsupported_format(
    tmp_path: Path, sample_rgb: np.ndarray
) -> None:
    """Verify ValueError is raised for an unsupported output format."""
    with pytest.raises(ValueError):
        save_image(sample_rgb, tmp_path / "out.xyz")


def test_save_image_protects_raw_data_dir(sample_rgb: np.ndarray) -> None:
    """Verify writing inside RAW_DATA_DIR is blocked."""
    with pytest.raises(PermissionError):
        save_image(sample_rgb, RAW_DATA_DIR / "overwrite_attempt.png")


def test_show_image_opencv_and_pillow(
    monkeypatch: pytest.MonkeyPatch, sample_rgb: np.ndarray
) -> None:
    """Verify show_image calls OpenCV/Pillow display hooks without blocking."""
    imshow_mock = MagicMock()
    waitkey_mock = MagicMock(return_value=0)
    destroy_mock = MagicMock()
    monkeypatch.setattr(cv2, "imshow", imshow_mock)
    monkeypatch.setattr(cv2, "waitKey", waitkey_mock)
    monkeypatch.setattr(cv2, "destroyAllWindows", destroy_mock)

    show_image(sample_rgb, title="Test Window", wait_ms=1)
    imshow_mock.assert_called_once()
    waitkey_mock.assert_called_once_with(1)
    destroy_mock.assert_called_once()

    pil_img = Image.fromarray(sample_rgb)
    pil_show_mock = MagicMock()
    monkeypatch.setattr(pil_img, "show", pil_show_mock)
    show_image(pil_img, title="PIL Window")
    pil_show_mock.assert_called_once_with(title="PIL Window")


def test_show_image_rejects_invalid_input() -> None:
    """Verify show_image raises ValueError for None or empty arrays."""
    with pytest.raises(ValueError):
        show_image(None)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        show_image(np.array([], dtype=np.uint8))

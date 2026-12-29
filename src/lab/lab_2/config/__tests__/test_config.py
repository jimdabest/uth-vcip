"""Unit tests for Lab 2 configuration."""

from pathlib import Path

from src.lab.lab_2.config import (
    DEFAULT_BRIGHTNESS_DELTA,
    DEFAULT_CONTRAST_ALPHA,
    DEFAULT_KERNEL_SIZE,
    DEFAULT_THRESHOLD,
    LAB2_ROOT,
    OUTPUT_DIR,
    PIXEL_MAX,
    PIXEL_MIN,
    RAW_DATA_DIR,
    REPO_ROOT,
    ensure_output_dir,
)


def test_paths_hierarchy() -> None:
    """Verify Lab 2 paths resolve under the repository root."""
    assert REPO_ROOT.is_dir()
    assert LAB2_ROOT == REPO_ROOT / "src" / "lab" / "lab_2"
    assert RAW_DATA_DIR == REPO_ROOT / ".data" / "lab" / "lab2"
    assert OUTPUT_DIR == LAB2_ROOT / "output"


def test_ensure_output_dir_creates_directory(tmp_path: Path) -> None:
    """Verify ensure_output_dir creates a missing target directory."""
    target = tmp_path / "lab2" / "output"
    created = ensure_output_dir(target)
    assert created == target
    assert target.is_dir()


def test_settings_defaults() -> None:
    """Verify Lab 2 default settings are valid."""
    assert PIXEL_MIN == 0
    assert PIXEL_MAX == 255
    assert DEFAULT_CONTRAST_ALPHA > 0
    assert PIXEL_MIN <= DEFAULT_THRESHOLD <= PIXEL_MAX
    assert DEFAULT_KERNEL_SIZE >= 3 and DEFAULT_KERNEL_SIZE % 2 == 1
    assert isinstance(DEFAULT_BRIGHTNESS_DELTA, (int, float))

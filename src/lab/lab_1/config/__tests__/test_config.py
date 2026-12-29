"""Unit tests for Lab 1 configuration."""

from pathlib import Path

from src.lab.lab_1.config import (
    DEFAULT_COLOR_ORDER,
    DEFAULT_OUTPUT_FORMAT,
    LAB1_ROOT,
    OUTPUT_DIR,
    RAW_DATA_DIR,
    REPO_ROOT,
    SUPPORTED_BACKENDS,
    SUPPORTED_FORMATS,
    ensure_output_dir,
)


def test_paths_hierarchy() -> None:
    """Verify Lab 1 paths resolve under the repository root."""
    assert REPO_ROOT.is_dir()
    assert LAB1_ROOT == REPO_ROOT / "src" / "lab" / "lab_1"
    assert RAW_DATA_DIR == REPO_ROOT / ".data" / "lab" / "lab1"
    assert OUTPUT_DIR == LAB1_ROOT / "output"


def test_ensure_output_dir_creates_directory(tmp_path: Path) -> None:
    """Verify ensure_output_dir creates a missing target directory."""
    target = tmp_path / "nested" / "output"
    created = ensure_output_dir(target)
    assert created == target
    assert target.is_dir()


def test_settings_defaults() -> None:
    """Verify expected formats and backends are configured."""
    assert ".png" in SUPPORTED_FORMATS
    assert ".jpg" in SUPPORTED_FORMATS
    assert ".webp" in SUPPORTED_FORMATS
    assert DEFAULT_OUTPUT_FORMAT in SUPPORTED_FORMATS
    assert "opencv" in SUPPORTED_BACKENDS
    assert "pillow" in SUPPORTED_BACKENDS
    assert DEFAULT_COLOR_ORDER == "RGB"

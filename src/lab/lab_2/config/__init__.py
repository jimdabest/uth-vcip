"""Configuration package for Lab 2."""

from .paths import (
    DEFAULT_SAMPLE_IMAGE,
    LAB2_ROOT,
    OUTPUT_DIR,
    RAW_DATA_DIR,
    REPO_ROOT,
    ensure_output_dir,
)
from .settings import (
    DEFAULT_BRIGHTNESS_DELTA,
    DEFAULT_CONTRAST_ALPHA,
    DEFAULT_KERNEL_SIZE,
    DEFAULT_THRESHOLD,
    PIXEL_MAX,
    PIXEL_MIN,
)

__all__ = [
    "REPO_ROOT",
    "LAB2_ROOT",
    "RAW_DATA_DIR",
    "OUTPUT_DIR",
    "DEFAULT_SAMPLE_IMAGE",
    "ensure_output_dir",
    "PIXEL_MIN",
    "PIXEL_MAX",
    "DEFAULT_BRIGHTNESS_DELTA",
    "DEFAULT_CONTRAST_ALPHA",
    "DEFAULT_THRESHOLD",
    "DEFAULT_KERNEL_SIZE",
]

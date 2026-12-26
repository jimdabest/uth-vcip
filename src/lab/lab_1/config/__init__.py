"""Configuration package for Lab 1."""

from .paths import (
    DEFAULT_SAMPLE_IMAGE,
    LAB1_ROOT,
    OUTPUT_DIR,
    RAW_DATA_DIR,
    REPO_ROOT,
    ensure_output_dir,
)
from .settings import (
    DEFAULT_COLOR_ORDER,
    DEFAULT_OUTPUT_FORMAT,
    DEFAULT_WINDOW_TITLE,
    SUPPORTED_BACKENDS,
    SUPPORTED_FORMATS,
)

__all__ = [
    "REPO_ROOT",
    "LAB1_ROOT",
    "RAW_DATA_DIR",
    "OUTPUT_DIR",
    "DEFAULT_SAMPLE_IMAGE",
    "ensure_output_dir",
    "SUPPORTED_FORMATS",
    "SUPPORTED_BACKENDS",
    "DEFAULT_OUTPUT_FORMAT",
    "DEFAULT_WINDOW_TITLE",
    "DEFAULT_COLOR_ORDER",
]

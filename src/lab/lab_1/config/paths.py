"""Path definitions for Lab 1."""

from pathlib import Path

LAB1_ROOT: Path = Path(__file__).resolve().parents[1]
REPO_ROOT: Path = LAB1_ROOT.parents[2]

RAW_DATA_DIR: Path = REPO_ROOT / ".data" / "lab" / "lab1"
OUTPUT_DIR: Path = LAB1_ROOT / "output"
DEFAULT_SAMPLE_IMAGE: Path = RAW_DATA_DIR / "sample.png"


def ensure_output_dir(output_dir: Path = OUTPUT_DIR) -> Path:
    """Create the output directory if it does not exist and return it."""
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir

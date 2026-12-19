from pathlib import Path

from .config import WORKSPACE

ALLOWED = {
    ".py", ".js", ".jsx", ".ts", ".tsx",
    ".java", ".c", ".cpp", ".h",
    ".html", ".css", ".json", ".md",
    ".toml", ".yaml", ".yml",
    ".mql5", ".mq5", ".pine", ".sql"
}


def safe_path(relative_path: str) -> Path:
    target = (WORKSPACE / relative_path).resolve()

    if not target.is_relative_to(WORKSPACE):
        raise ValueError("Path outside workspace")

    if not target.is_file():
        raise FileNotFoundError(relative_path)

    if target.suffix.lower() not in ALLOWED:
        raise ValueError("Unsupported file type")

    return target


def read_file(relative_path: str) -> str:
    target = safe_path(relative_path)

    if target.stat().st_size > 200_000:
        raise ValueError("File is too large")

    return target.read_text(
        encoding="utf-8",
        errors="replace"
    )
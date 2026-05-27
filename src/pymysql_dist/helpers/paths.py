from __future__ import annotations

from pathlib import Path


def package_path(*parts: str) -> Path:
    return Path(__file__).resolve().parents[1].joinpath(*parts)


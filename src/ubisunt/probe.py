"""Inspect installed tools on the current machine."""

import shutil
from pathlib import Path

from ubisunt.config import ToolSpec


def resolve_path(tool: ToolSpec) -> Path | None:
    """Return the executable's path on PATH, or None if not installed."""
    found = shutil.which(tool.command)
    return Path(found) if found is not None else None

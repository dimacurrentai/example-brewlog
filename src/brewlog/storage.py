"""Reading and writing the JSON-lines log. One brew per line, append-only."""
from __future__ import annotations

import json
import os
from pathlib import Path

from .models import Brew


def default_path() -> Path:
    override = os.environ.get("BREWLOG_FILE")
    return Path(override) if override else Path.home() / ".brewlog.jsonl"


def append(path: Path, brew: Brew) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(brew.to_dict()) + "\n")


def load(path: Path) -> list[Brew]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as fh:
        return [Brew.from_dict(json.loads(line)) for line in fh if line.strip()]

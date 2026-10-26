"""Aggregate numbers over a list of brews."""
from __future__ import annotations

from collections import Counter

from .models import OTHER_LABEL


def format_seconds(seconds: int | None) -> str:
    if seconds is None:
        return "n/a"
    return f"{seconds // 60}:{seconds % 60:02d}"


def _avg(values: list[int]) -> int | None:
    return round(sum(values) / len(values)) if values else None


def summarize(brews) -> dict:
    by_method: dict[str, list[int]] = {}
    for b in brews:
        by_method.setdefault(b.method_label, []).append(b.seconds)
    return {
        "count": len(brews),
        # Legacy lines (e.g. old cold_brew) have untimed durations: count them, do not average them.
        "avg_seconds": _avg([b.seconds for b in brews if b.is_known_method]),
        "by_method": {
            label: {"count": len(s), "avg_seconds": None if label == OTHER_LABEL else _avg(s)}
            for label, s in sorted(by_method.items())
        },
        "by_roast": dict(sorted(Counter(b.roast.value for b in brews).items())),
    }

"""The Brew record and its JSON representation."""
from __future__ import annotations

from dataclasses import dataclass

from .kinds import BrewMethod, Roast

# Shown for log lines whose method is no longer (or not yet) a BrewMethod.
OTHER_LABEL = "other"


@dataclass(frozen=True)
class Brew:
    # A plain str only ever comes from reading an old or foreign log line.
    method: BrewMethod | str
    roast: Roast
    seconds: int
    dose_g: float
    logged_at: str
    notes: str = ""

    @property
    def is_known_method(self) -> bool:
        return isinstance(self.method, BrewMethod)

    @property
    def method_label(self) -> str:
        return self.method.value if self.is_known_method else OTHER_LABEL

    def to_dict(self) -> dict:
        return {
            "logged_at": self.logged_at,
            "method": self.method.value if self.is_known_method else self.method,
            "roast": self.roast.value,
            "seconds": self.seconds,
            "dose_g": self.dose_g,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Brew":
        raw = data["method"]
        try:
            method: BrewMethod | str = BrewMethod(raw)
        except ValueError:
            # Compatibility rule: never drop or reject a line we cannot map.
            method = raw
        return cls(
            method=method,
            roast=Roast(data["roast"]),
            seconds=int(data["seconds"]),
            dose_g=float(data["dose_g"]),
            logged_at=data["logged_at"],
            notes=data.get("notes", ""),
        )

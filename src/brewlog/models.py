"""The Brew record and its JSON representation."""
from __future__ import annotations

from dataclasses import dataclass

from .kinds import BrewMethod, Roast


@dataclass(frozen=True)
class Brew:
    method: BrewMethod
    roast: Roast
    seconds: int
    dose_g: float
    logged_at: str
    notes: str = ""

    @property
    def method_label(self) -> str:
        return self.method.value

    def to_dict(self) -> dict:
        return {
            "logged_at": self.logged_at,
            "method": self.method.value,
            "roast": self.roast.value,
            "seconds": self.seconds,
            "dose_g": self.dose_g,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Brew":
        return cls(
            method=BrewMethod(data["method"]),
            roast=Roast(data["roast"]),
            seconds=int(data["seconds"]),
            dose_g=float(data["dose_g"]),
            logged_at=data["logged_at"],
            notes=data.get("notes", ""),
        )

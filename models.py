"""Alarm data model."""

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class Alarm:
    time: str          # "07:30"
    label: str = ""
    enabled: bool = True
    id: str = field(default_factory=lambda: str(uuid4())[:8])

    def to_dict(self):
        return {
            "id": self.id,
            "time": self.time,
            "label": self.label,
            "enabled": self.enabled,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            time=data["time"],
            label=data.get("label", ""),
            enabled=data.get("enabled", True),
        )

    def __str__(self):
        status = "on" if self.enabled else "off"
        name = f' "{self.label}"' if self.label else ""
        return f"[{self.id}] {self.time}{name} [{status}]"

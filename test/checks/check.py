"""Einheitliches Ergebnisformat, das JEDER Check zurueckgibt (CheckResult)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

Status = Literal["pass", "fail", "warn"]


@dataclass
class CheckResult:
    status: Status
    check: str
    message: str
    step_name: str
    label: str | None = None
    element: str | None = None
    wcag_ref: str | None = None
    extra: dict = field(default_factory=dict)

    def as_dict(self) -> dict:
        return {
            "status": self.status,
            "check": self.check,
            "message": self.message,
            "step_name": self.step_name,
            "label": self.label,
            "element": self.element,
            "wcag_ref": self.wcag_ref,
            "extra": self.extra,
        }

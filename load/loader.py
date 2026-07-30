"""Liest eine Journey-YAML-Datei ein und validiert sie gegen load.schema.Journey."""

from __future__ import annotations

from pathlib import Path

import yaml
from pydantic import ValidationError

from .schema import Journey


class JourneyError(Exception):
    """Error, wenn eine YAML-Datei nicht gelesen oder nicht validiert werden kann."""


def load_and_validate(yaml_path: str | Path) -> Journey:
    path = Path(yaml_path)

    if not path.exists():
        raise JourneyError(f"Yaml-Journey nicht gefunden: {path}")

    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise JourneyError(f"YAML-Syntaxfehler in {path}:\n{exc}") from exc

    if raw is None:
        raise JourneyError(f"{path} ist leer.")

    try:
        return Journey.model_validate(raw)
    except ValidationError as exc:
        raise JourneyError(_format_validation_error(path, exc)) from exc


# ------------------------------------------------------------------------------


def _format_validation_error(path: Path, exc: ValidationError) -> str:
    lines = [f"Ungültige Journey-Konfiguration in {path}:"]
    for error in exc.errors():
        field = ".".join(str(part) for part in error["loc"])
        lines.append(f"  - Feld '{field}': {error['msg']}")
    return "\n".join(lines)

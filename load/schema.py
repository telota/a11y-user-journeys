"""Pydantic-Schema fuer Journey-Definitionen."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Step(BaseModel):
    """Ein einzelner Schritt innerhalb einer Journey."""

    name: str = Field(..., description="Name des Journey-Schritts (sollte in der Journey eindeutig sein)")
    action: str = Field(..., description="Name der Aktion, die ausgefuehrt wird (muss in test/actions registriert sein)")
    selector: str | None = Field(None, description="CSS-Selektor, auf den die Aktion angewendet wird (optional)")
    path: str | None = Field(None, description="Relative Pfadangabe gegen base_url der Journey (optional)")
    value: str | None = Field(None, description="Wert fuer eine Eingabe, falls fuer die Aktion benoetigt (optional)")
    times: int | None = Field(None, description="Anzahl der Wiederholungen einer Aktion (optional)")
    label: str | None = Field(None, description="Gruppierungslabel fuer den Report (optional)")
    checks: list[str] = Field(default_factory=list, description="Check(s), die nach dieser Aktion laufen")


class Journey(BaseModel):
    """Eine vollstaendige Journey-Definition, wie sie in einer YAML-Datei steht."""

    user_journey: str = Field(..., description="Name der Journey (Angabe in snake_case)")
    edition: str = Field(..., description="Edition, zu der diese Journey gehoert")
    description: str = Field(..., description="Kurzbeschreibung, was diese Journey abbildet")
    base_url: str = Field(..., description="Basis-URL, gegen die getestet wird")
    steps: list[Step] = Field(..., min_length=1, description="Die einzelnen Schritte der Journey")

"""Registry fuer Actions."""

from __future__ import annotations

from test.actions.registry import ACTION_REGISTRY, register_action

# Neue Action-Dateien hier ergaenzen (der Import registriert sie ueber den Dekorator).
from test.actions import navigation, interaction

"""Registry fuer Checks."""

from __future__ import annotations

from test.checks.registry import CHECK_REGISTRY, register_check

# Neue Check-Dateien hier ergaenzen (der Import registriert sie ueber den Dekorator).
from test.checks import axe, focus

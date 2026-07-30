"""Registry fuer Actions."""

from __future__ import annotations

from typing import Callable

ACTION_REGISTRY: dict[str, Callable] = {}


def register_action(name: str):
    def decorator(fn: Callable) -> Callable:
        if name in ACTION_REGISTRY:
            raise ValueError(f"Action '{name}' ist bereits registriert.")
        ACTION_REGISTRY[name] = fn
        return fn

    return decorator

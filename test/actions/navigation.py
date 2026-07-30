"""Aktionen rund um Navigation:"""

from __future__ import annotations

from test.actions import register_action


@register_action("goto")
def action_goto(page, step, journey) -> None:
    if not step.path:
        raise ValueError(f"Schritt '{step.name}': action 'goto' braucht eine path-Angabe.")
    url = journey.base_url.rstrip("/") + "/" + step.path.lstrip("/")
    page.goto(url, wait_until="load") # alternativ auch "networkidle", "commit", "domcontentloaded" möglich


@register_action("wait_for_selector")
def action_wait_for_selector(page, step, journey) -> None:
    if not step.selector:
        raise ValueError(f"Schritt '{step.name}': action 'wait_for_selector' braucht eine selector-Angabe.")
    page.wait_for_selector(step.selector, state="visible")

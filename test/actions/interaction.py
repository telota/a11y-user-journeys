"""Aktionen rund um Nutzer*innen-Interaktion."""

from __future__ import annotations

from test.actions import register_action
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


@register_action("click")
def action_click(page, step, journey) -> None:
    if not step.selector:
        raise ValueError(f"Schritt '{step.name}': action 'click' braucht eine selector-Angabe.")
    page.click(step.selector)


@register_action("fill")
def action_fill(page, step, journey) -> None:
    if not step.selector:
        raise ValueError(f"Schritt '{step.name}': action 'fill' braucht eine selector-Angabe.")
    if not step.value:
        raise ValueError(f"Schritt '{step.name}': action 'fill' braucht eine value-Angabe.")
    page.fill(step.selector, step.value)


@register_action("keyboard_tab_sequence")
def action_tab_sequence(page, step, journey) -> None:
    if not step.times:
        raise ValueError(f"Schritt '{step.name}': action 'keyboard_tab_sequence' braucht eine times-Angabe.")
    for _ in range(step.times):
        page.keyboard.press("Tab")

@register_action("keyboard_enter")
def action_keyboard_enter(page, step, journey) -> None:
    try:
        with page.expect_navigation(timeout=10000):
            page.keyboard.press("Enter")
    except PlaywrightTimeoutError:
        raise ValueError(f"Schritt '{step.name}': action 'keyboard_enter' konnte keine Navigation ausloesen, da Timeout von 10 Sekunden ueberschritten wurde.")

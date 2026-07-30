"""Check, ob nach mehrfachem Tab-Druecken der Fokus noch innerhalb eines erwarteten Containers liegt.

Fokus-Verlust-Erkennung fuer offene Dialoge; folgt teils WCAG 2.4.3:
https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html
"""

from __future__ import annotations

from test.checks import register_check
from test.checks.check import CheckResult


@register_check("check_focus")
def check_focus_trap(page, step, journey) -> list[CheckResult]:
    if not step.selector:
        return [
            CheckResult(
                status="warn",
                check="check_focus",
                message=(
                    "Check 'check_focus' uebersprungen: der Schritt hat keine selector-Angabe, "
                    "gegen die der Fokus geprueft werden koennte."
                ),
                step_name=step.name,
                label=step.label,
            )
        ]

    focus_is_inside = page.evaluate(
        """(containerSelector) => {
            const container = document.querySelector(containerSelector);
            if (!container) return null;
            return container.contains(document.activeElement);
        }""",
        step.selector,
    )

    if focus_is_inside is None:
        return [
            CheckResult(
                status="warn",
                check="check_focus",
                message=f"CSS-Selektor '{step.selector}' wurde im DOM nicht gefunden.",
                step_name=step.name,
                label=step.label,
                element=step.selector,
            )
        ]

    if focus_is_inside:
        return [
            CheckResult(
                status="pass",
                check="check_focus",
                message="Fokus bleibt innerhalb des erwarteten Containers.",
                step_name=step.name,
                label=step.label,
                element=step.selector,
                wcag_ref="2.4.3",
            )
        ]

    return [
        CheckResult(
            status="fail",
            check="check_focus",
            message="Fokus verlaesst den erwarteten Container.",
            step_name=step.name,
            label=step.label,
            element=step.selector,
            wcag_ref="2.4.3",
        )
    ]

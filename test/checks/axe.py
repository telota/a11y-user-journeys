"""axe_scan: fuehrt einen axe-core-Test auf der aktuellen Seite durch und wertet Verstoesse aus """

from __future__ import annotations

from axe_playwright_python.sync_playwright import Axe

from test.checks import register_check
from test.checks.check import CheckResult

axe = Axe()


@register_check("axe_scan")
def check_axe_scan(page, step, journey) -> list[CheckResult]:
    violations = axe.run(page).response.get("violations", [])

    if not violations:
        return [
            CheckResult(
                status="pass",
                check="axe_scan",
                message="Keine axe-core-Verstoesse gefunden.",
                step_name=step.name,
                label=step.label,
            )
        ]

    results: list[CheckResult] = []
    for violation in violations:
        wcag_tags = [t for t in violation.get("tags", []) if t.startswith("wcag")]
        affected_elements = ", ".join(
            node.get("target", ["?"])[0] for node in violation.get("nodes", [])[:3]
        )
        results.append(
            CheckResult(
                status="fail",
                check="axe_scan",
                message=f"{violation.get('help', 'Verstoss')} ({violation.get('id')})",
                step_name=step.name,
                label=step.label,
                element=affected_elements or None,
                wcag_ref=", ".join(wcag_tags) or None,
                extra={"impact": violation.get("impact")},
            )
        )
    return results

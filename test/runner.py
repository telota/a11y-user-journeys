"""Orchestriert User Journey, Yaml > Import > Test (Aktionen, Checks) > Report"""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import sync_playwright

from test.actions import ACTION_REGISTRY
from test.checks import CHECK_REGISTRY
from test.checks.check import CheckResult
from load.loader import load_and_validate


def run_journey(yaml_path: str | Path) -> tuple[str, list[CheckResult]]:
    journey = load_and_validate(yaml_path)
    results: list[CheckResult] = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        for step in journey.steps:
            action_fn = ACTION_REGISTRY.get(step.action)
            if action_fn is None:
                raise ValueError(
                    f"Schritt '{step.name}': unbekannte Aktion '{step.action}'. "
                    f"Verfügbare Aktionen: {sorted(ACTION_REGISTRY.keys())}"
                )
            action_fn(page, step, journey)

            for check_name in step.checks:
                check_fn = CHECK_REGISTRY.get(check_name)
                if check_fn is None:
                    raise ValueError(
                        f"Schritt '{step.name}': unbekannter Check '{check_name}'. "
                        f"Verfügbare Checks: {sorted(CHECK_REGISTRY.keys())}"
                    )
                results.extend(check_fn(page, step, journey))

        browser.close()

    return journey.user_journey, results

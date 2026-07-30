"""Erzeugt HTML- und JSON-Reports aus einer Liste von CheckResult-Objekten """

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from test.checks.check import CheckResult

STATUS_COLORS = {"pass": "#1a7f37", "fail": "#cf222e", "warn": "#d89104"}


def generate(user_journey: str, results: list[CheckResult], out_dir: str | Path = "reports") -> tuple[Path, Path]:
    out_dir = Path(out_dir)

    json_path = out_dir / "json" / f"{user_journey}.json"
    html_path = out_dir / "html" / f"{user_journey}.html"
    json_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "user_journey": user_journey,
        "summary": _summarize(results),
        "results": [r.as_dict() for r in results],
    }
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    html_path.write_text(_render_html(user_journey, results), encoding="utf-8")

    return html_path, json_path


def _summarize(results: list[CheckResult]) -> dict:
    counts = {"pass": 0, "fail": 0, "warn": 0}
    for r in results:
        counts[r.status] += 1
    return counts


def _render_html(user_journey: str, results: list[CheckResult]) -> str:
    by_label: dict[str, list[CheckResult]] = defaultdict(list)
    for r in results:
        by_label[r.label or "(ohne label)"].append(r)

    summary = _summarize(results)
    overall_status = "fail" if summary["fail"] else ("warn" if summary["warn"] else "pass")

    sections = []
    for label, area_results in by_label.items():
        rows = "\n".join(_render_row(r) for r in area_results)
        sections.append(f"<h2>{label}</h2>\n<table>{rows}</table>")

    return f"""
<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>A11y-Report: {user_journey}</title>
<style>
  body {{ font-family: system-ui, sans-serif; margin: 2rem; color: #1f2328; }}
  h1 {{ border-bottom: 2px solid #1f2328; padding-bottom: .5rem; }}
  table {{ width: 100%; border-collapse: collapse; margin-bottom: 2rem; }}
  td, th {{ text-align: left; padding: .5rem; border-bottom: 1px solid #d0d7de; vertical-align: top; }}
  .status {{ font-weight: bold; text-transform: uppercase; font-size: .85rem; }}
  .summary span {{ margin-right: 1.5rem; font-weight: bold; }}
</style>
</head>
<body>
  <h1>A11y-Report: {user_journey} <span class="status" style="color:{STATUS_COLORS[overall_status]}">[{overall_status}]</span></h1>
  <p class="summary">
    <span style="color:{STATUS_COLORS['pass']}">Pass: {summary['pass']}</span>
    <span style="color:{STATUS_COLORS['fail']}">Fail: {summary['fail']}</span>
    <span style="color:{STATUS_COLORS['warn']}">Warn: {summary['warn']}</span>
  </p>
  {''.join(sections)}
</body>
</html>
"""


def _render_row(r: CheckResult) -> str:
    color = STATUS_COLORS[r.status]
    wcag = f" &middot; WCAG {r.wcag_ref}" if r.wcag_ref else ""
    element = f"<br><code>{r.element}</code>" if r.element else ""
    return (
        f"<tr>"
        f"<td class='status' style='color:{color}'>{r.status}</td>"
        f"<td>{r.step_name}</td>"
        f"<td>{r.check}</td>"
        f"<td>{r.message}{wcag}{element}</td>"
        f"</tr>"
    )

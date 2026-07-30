"""a11y-journeys - deklarative A11y-Tests auf Basis von YAML-User-Journeys.

Nutzung:
  python main.py <journey.yml oder Ordner mit *.yml>
"""

from __future__ import annotations

import sys
from pathlib import Path

from load.loader import JourneyError
from test.report import generate
from test.runner import run_journey


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1

    target = Path(sys.argv[1])
    yaml_files = [target] if target.is_file() else sorted(target.glob("*.yml"))

    if not yaml_files:
        print(f"Keine YAML-Dateien gefunden unter: {target}")
        return 1

    exit_code = 0
    for yaml_file in yaml_files:
        print(f"\n=== Journey: {yaml_file.name} ===")
        try:
            user_journey, results = run_journey(yaml_file)
        except JourneyError as exc:
            print(str(exc))
            exit_code = 1
            continue

        html_path, _ = generate(user_journey, results)

        fails = sum(1 for r in results if r.status == "fail")
        warns = sum(1 for r in results if r.status == "warn")
        passes = sum(1 for r in results if r.status == "pass")
        print(f"  Pass: {passes}  Warn: {warns}  Fail: {fails}")
        print(f"  Report: {html_path}")

        if fails:
            exit_code = 1

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())

# a11y-user-journeys

A small accessibility testing tool driven by declarative YAML "user journeys", combining [Playwright](https://playwright.dev/) with [axe-core](https://github.com/dequelabs/axe-core).

> basic framework; actions and checks will grow over time.

## How it works

```
YAML journey → validation → browser run (Playwright) → checks → report
```

```
.
├── main.py             entry point: python main.py <journey.yml | folder>
├── journeys/           journeys as YAML (data, not code)
├── load/               parsing + Pydantic schema validation
└── test/
    ├── runner.py       runs actions + checks for each step
    ├── report.py       writes HTML + JSON reports
    ├── actions/        what a step does (goto, click, fill, …)
    └── checks/         what gets checked (axe_scan, check_focus, …)
```

## Getting started

Requires Python >= 3.11 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run playwright install chromium

uv run python main.py journeys/edition/example_journey.yml   # single journey
uv run python main.py journeys/edition                       # all *.yml in a folder
```

Reports are written to `reports/html/` and `reports/json/`.

## Extending it

Write new journeys following `journeys/edition/example_journey.yml` (fields documented in `load/schema.py`).

To add a new action or check, three steps:

1. Write a function that does the work, e.g. in `test/checks/new_check.py`.
2. Put `@register_check("new_check")` (or `@register_action("new_action")`) directly above it. This is what makes the name usable in a journey YAML file.
3. Add one import line for your new file in `test/checks/__init__.py` (or `test/actions/__init__.py`).

See `test/checks/focus.py` and `test/checks/axe.py` as examples to copy from.

## License

MIT, see [LICENSE](LICENSE).

#!/usr/bin/env python3
"""Validate the canonical AI Cycle datasets and alert presentation."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "agent-vault"
CYCLE = VAULT / "40 Data" / "AI Cycle"
CSV_FILES = (
    "demand.csv",
    "capex.csv",
    "supply.csv",
    "power-facility-delivery.csv",
    "gpu-clusters.csv",
    "reversal-alerts.csv",
)
MARKDOWN_FILES = (
    "AI Cycle.md",
    "AI Cycle Daily Notes.md",
    "AI Cycle Data Collection Requirements.md",
    "AI Cycle Source Ledger.md",
)
REQUIRED_SIGNALS = {
    "book_to_bill",
    "backlog_rpo_deceleration",
    "leasing_weakness",
    "pipeline_slippage",
}
VALID_ALERTS = {
    ("green", "no_signal"),
    ("yellow", "watch"),
    ("red", "alert"),
    ("gray", "insufficient_data"),
}


def fail(message: str) -> None:
    raise ValueError(message)


def read_csv(name: str) -> list[dict[str, str]]:
    path = CYCLE / name
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    if not reader.fieldnames:
        fail(f"{name}: missing header")
    for index, row in enumerate(rows, start=2):
        if None in row:
            fail(f"{name}:{index}: row has more fields than the header")
    return rows


def validate_frontmatter(name: str) -> str:
    path = CYCLE / name
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{name}: missing YAML frontmatter")
    try:
        frontmatter = text.split("---\n", 2)[1]
    except IndexError as error:
        raise ValueError(f"{name}: unterminated YAML frontmatter") from error
    for key in ("title:", "artifact: true", "updated:"):
        if key not in frontmatter:
            fail(f"{name}: frontmatter missing {key}")
    return text


def validate_wikilinks(texts: dict[str, str]) -> None:
    available = {
        candidate.name
        for candidate in VAULT.rglob("*")
        if candidate.is_file()
    }
    available.update(
        candidate.stem
        for candidate in VAULT.rglob("*")
        if candidate.is_file()
    )
    for name, text in texts.items():
        for raw_target in re.findall(r"\[\[([^\]]+)\]\]", text):
            target = raw_target.split("|", 1)[0].split("#", 1)[0].strip()
            if target and Path(target).name not in available:
                fail(f"{name}: unresolved Wikilink [[{target}]]")


def validate_alerts(rows: list[dict[str, str]]) -> tuple[str, list[dict[str, str]]]:
    if not rows:
        fail("reversal-alerts.csv: no alert rows")
    latest = max(row["run_date"] for row in rows)
    latest_rows = [row for row in rows if row["run_date"] == latest]
    present = {row["signal_family"] for row in latest_rows}
    missing = REQUIRED_SIGNALS - present
    if missing:
        fail(f"reversal-alerts.csv: {latest} missing signals: {sorted(missing)}")
    for row in latest_rows:
        pair = (row["alert_level"], row["status"])
        if pair not in VALID_ALERTS:
            fail(
                "reversal-alerts.csv: invalid alert pair "
                f"{pair} for {row['signal_family']}"
            )
        for field in ("coverage", "trigger_rule", "evidence_summary", "confidence", "follow_up"):
            if not row[field].strip():
                fail(
                    "reversal-alerts.csv: "
                    f"{row['signal_family']} missing {field}"
                )
    return latest, latest_rows


def validate_daily_notes(text: str, latest: str) -> None:
    headings = re.findall(r"^## (\d{4}-\d{2}-\d{2}) ", text, flags=re.MULTILINE)
    if headings != sorted(headings, reverse=True):
        fail("AI Cycle Daily Notes.md: date headings are not reverse chronological")
    match = re.search(
        rf"^## {re.escape(latest)} .+?(?=^## \d{{4}}-\d{{2}}-\d{{2}} |\Z)",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not match:
        fail(f"AI Cycle Daily Notes.md: missing latest section {latest}")
    section = match.group(0)
    for marker in (
        "### 反转预警仪表盘",
        "Book-to-bill",
        "Backlog / RPO",
        "租赁走弱",
        "Pipeline 滑坡",
    ):
        if marker not in section:
            fail(f"AI Cycle Daily Notes.md: {latest} missing {marker}")


def validate_html(latest: str, latest_rows: list[dict[str, str]]) -> None:
    text = (CYCLE / "AI Cycle Research Report.html").read_text(encoding="utf-8")
    for marker in (
        latest,
        'aria-label="反转预警仪表盘"',
        "Book-to-bill",
        "Backlog / RPO",
        "Leasing",
        "Pipeline slippage",
    ):
        if marker not in text:
            fail(f"AI Cycle Research Report.html: missing {marker}")
    lowered = text.lower()
    for marker in ("yellow / watch", "red / alert"):
        if marker not in lowered:
            fail(f"AI Cycle Research Report.html: missing {marker}")
    displayed = re.findall(
        r'<div class="alert-state(?: (?:gray|red))?">([^<]+)</div>',
        text,
    )
    expected = [
        f"{row['alert_level']} / {row['status'].replace('_', ' ')}"
        for row in latest_rows
    ]
    if sorted(displayed) != sorted(expected):
        fail(
            "AI Cycle Research Report.html: dashboard states do not match "
            "reversal-alerts.csv"
        )


def main() -> int:
    parsed = {name: read_csv(name) for name in CSV_FILES}
    markdown = {name: validate_frontmatter(name) for name in MARKDOWN_FILES}
    validate_wikilinks(markdown)
    latest, latest_rows = validate_alerts(parsed["reversal-alerts.csv"])
    validate_daily_notes(markdown["AI Cycle Daily Notes.md"], latest)
    validate_html(latest, latest_rows)
    print(f"AI Cycle validation passed for alert run {latest}.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as error:
        print(f"AI Cycle validation failed: {error}", file=sys.stderr)
        raise SystemExit(1)

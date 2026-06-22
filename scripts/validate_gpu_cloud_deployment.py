#!/usr/bin/env python3
"""Validate the GPU cloud deployment daily artifact set."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "agent-vault" / "reports"
CSV_PATH = REPORTS / "gpu-cloud-deployment-daily-data.csv"
REPORT_MD = REPORTS / "gpu-cloud-deployment-daily.md"
LEDGER_MD = REPORTS / "gpu-cloud-deployment-source-ledger.md"
HTML_PATH = REPORTS / "gpu-cloud-deployment-daily.html"

EXPECTED_HEADERS = [
    "run_date",
    "region_group",
    "entity",
    "ticker",
    "category",
    "latest_source_date",
    "data_date",
    "gpu_disclosure",
    "gpu_model_supplier",
    "operational_footprint",
    "under_construction_or_planned",
    "power_capacity_or_estimate",
    "daily_power_cost_estimate",
    "business_load_or_tokens",
    "total_compute_metric",
    "capex_or_investment",
    "supply_constraints",
    "change_vs_prior_run",
    "change_reason",
    "confidence",
    "source_refs",
    "estimate_method",
]


def fail(message: str) -> None:
    raise ValueError(message)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def validate_frontmatter(path: Path) -> str:
    text = read_text(path)
    if not text.startswith("---\n"):
      fail(f"{path.name}: missing YAML frontmatter")
    for marker in ("title:", "artifact: true", "updated: 2026-06-22", "agent: investment-analyst-agent"):
        if marker not in text.split("---\n", 2)[1]:
            fail(f"{path.name}: missing frontmatter marker {marker}")
    return text


def validate_csv() -> list[dict[str, str]]:
    with CSV_PATH.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    if reader.fieldnames != EXPECTED_HEADERS:
        fail("gpu-cloud-deployment-daily-data.csv: unexpected headers")
    if len(rows) != 13:
        fail("gpu-cloud-deployment-daily-data.csv: expected 13 tracked companies")
    groups = {row["region_group"] for row in rows}
    if groups != {"Domestic", "International"}:
        fail("gpu-cloud-deployment-daily-data.csv: missing Domestic/International split")
    run_dates = {row["run_date"] for row in rows}
    if run_dates != {"2026-06-22"}:
        fail("gpu-cloud-deployment-daily-data.csv: expected only 2026-06-22 rows")
    for row in rows:
        if not row["entity"].strip() or not row["confidence"].strip() or not row["source_refs"].strip():
            fail(f"gpu-cloud-deployment-daily-data.csv: incomplete row for {row['entity']}")
    return rows


def validate_wikilinks(texts: dict[str, str]) -> None:
    available = {candidate.name for candidate in ROOT.joinpath("agent-vault").rglob("*") if candidate.is_file()}
    available.update(candidate.stem for candidate in ROOT.joinpath("agent-vault").rglob("*") if candidate.is_file())
    for name, text in texts.items():
        for raw_target in re.findall(r"\[\[([^\]]+)\]\]", text):
            target = raw_target.split("|", 1)[0].split("#", 1)[0].strip()
            if target and Path(target).name not in available:
                fail(f"{name}: unresolved Wikilink [[{target}]]")


def validate_ledger(text: str) -> None:
    for marker in ("| D1 |", "| I9 |", "| A2 |", "## Estimation Rules", "## Coverage Limits"):
        if marker not in text:
            fail(f"gpu-cloud-deployment-source-ledger.md: missing {marker}")


def validate_report(text: str) -> None:
    for marker in (
        "# GPU Cloud Deployment Daily",
        "## Executive Summary",
        "## Domestic Snapshot",
        "## International Snapshot",
        "[[gpu-cloud-deployment-daily.html]]",
    ):
        if marker not in text:
            fail(f"gpu-cloud-deployment-daily.md: missing {marker}")


def validate_html(text: str) -> None:
    for marker in (
        "GPU 云服务部署每日研究报告",
        "国内统计表",
        "国际统计表",
        "2026-06-22 11:09 CST",
        "未发现 2026-06-18 之后新增高质量公开数据",
    ):
        if marker not in text:
            fail(f"gpu-cloud-deployment-daily.html: missing {marker}")


def main() -> int:
    rows = validate_csv()
    texts = {
        REPORT_MD.name: validate_frontmatter(REPORT_MD),
        LEDGER_MD.name: validate_frontmatter(LEDGER_MD),
    }
    validate_wikilinks(texts)
    validate_ledger(texts[LEDGER_MD.name])
    validate_report(texts[REPORT_MD.name])
    validate_html(read_text(HTML_PATH))
    domestic = sum(1 for row in rows if row["region_group"] == "Domestic")
    international = sum(1 for row in rows if row["region_group"] == "International")
    print(
        "GPU cloud deployment validation passed "
        f"for {domestic} domestic and {international} international rows."
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as error:
        print(f"GPU cloud deployment validation failed: {error}", file=sys.stderr)
        raise SystemExit(1)

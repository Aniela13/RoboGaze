#!/usr/bin/env python3
"""Generate manufacturing/BOM.md from manufacturing/bom.csv."""

from __future__ import annotations

import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = REPO_ROOT / "manufacturing/bom.csv"
MD_PATH = REPO_ROOT / "manufacturing/BOM.md"


def format_link(link: str) -> str:
    if link.startswith("http"):
        return f"[Link]({link})"
    return f"[`{link}`](../{link})"


def main() -> None:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    parts = [r for r in rows if r["category"] != "Tool"]
    tools = [r for r in rows if r["category"] == "Tool"]

    lines = [
        "# Bill of Materials (BOM) — RoboGaze",
        "",
        "> Auto-generated from [`bom.csv`](bom.csv) by [`scripts/generate_bom.py`](../scripts/generate_bom.py). Edit `bom.csv` and re-run the script to update this table.",
        "",
        "## Components & Fasteners",
        "",
        "| Component | Category | Qty | Spec / Variant | Kit | Reference | Notes |",
        "| --- | --- | :---: | --- | --- | --- | --- |",
    ]
    for r in parts:
        lines.append(
            f"| {r['component']} | {r['category']} | {r['quantity']} | {r['spec_or_variant']} | "
            f"`{r['kit']}` | {format_link(r['reference_link'])} | {r['notes']} |"
        )

    lines.extend([
        "",
        "## Required Tools",
        "",
        "| Tool | Qty | Specification | Notes |",
        "| --- | :---: | --- | --- |",
    ])
    for r in tools:
        lines.append(f"| {r['component']} | {r['quantity']} | {r['spec_or_variant']} | {r['notes']} |")

    lines.extend([
        "",
        "## Estimated Filament Weight",
        "",
        "| Kit | Material | Estimated Weight | Source |",
        "| --- | --- | --- | --- |",
        "| `head/ov9732` (helmet v2 + rear latch) | PETG / PLA+ | ~65–75 g (15% infill, 3–4 walls) / ~105–108 g solid B-Rep | `cad/build_report.json` |",
        "| `head/zed-mini` / `zed-mini-neck-2dof` plate | PLA (incl. tree supports) | **145.48 g** (48.00 m, ~7 h 05 m on Bambu Lab A1 mini) | `hardware/head/zed-mini-neck-2dof/print/twist-head-mounts.3mf` |",
        "",
    ])

    MD_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"[bom] Generated {MD_PATH.relative_to(REPO_ROOT)} ({len(rows)} entries)")


if __name__ == "__main__":
    main()

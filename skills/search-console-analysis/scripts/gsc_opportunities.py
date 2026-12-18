#!/usr/bin/env python3
"""List near-page-one and low-CTR rows from a Search Console Performance CSV export.

Reads the Queries.csv or Pages.csv file from a Performance report export. The first
column is the query or page; the others must include Clicks, Impressions, CTR and
Position. Output is a starting list for review, not a verdict.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

BANDS = ((1, 3), (3, 5), (5, 10), (10, 20), (20, 1000))


def number(value: str) -> float:
    return float(value.strip().replace(",", "").replace("%", "") or 0)


def load(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        header = [cell.strip().lower() for cell in next(reader)]
        missing = {"clicks", "impressions", "position"} - set(header)
        if missing:
            raise SystemExit(f"{path}: missing column(s): {', '.join(sorted(missing))}")
        rows = []
        for cells in reader:
            if not cells or not cells[0].strip():
                continue
            values = dict(zip(header, cells))
            clicks = number(values["clicks"])
            impressions = number(values["impressions"])
            rows.append({
                "key": cells[0].strip(),
                "clicks": clicks,
                "impressions": impressions,
                "ctr": clicks / impressions if impressions else 0.0,
                "position": number(values["position"]),
            })
        return rows


def band(position: float) -> tuple[int, int]:
    for low, high in BANDS:
        if low <= position < high:
            return (low, high)
    return BANDS[-1]


def analyze(rows: list[dict], min_impressions: float, ctr_ratio: float) -> tuple[list, list]:
    totals: dict[tuple[int, int], list[float]] = {}
    for row in rows:
        clicks_impressions = totals.setdefault(band(row["position"]), [0.0, 0.0])
        clicks_impressions[0] += row["clicks"]
        clicks_impressions[1] += row["impressions"]
    baseline = {key: (c / i if i else 0.0) for key, (c, i) in totals.items()}

    eligible = [r for r in rows if r["impressions"] >= min_impressions]
    near = sorted(
        (r for r in eligible if 4 <= r["position"] <= 20),
        key=lambda r: r["impressions"], reverse=True,
    )
    low_ctr = []
    for row in eligible:
        expected = baseline[band(row["position"])]
        if expected and row["ctr"] < expected * ctr_ratio:
            low_ctr.append({**row, "baseline": expected})
    low_ctr.sort(key=lambda r: r["impressions"], reverse=True)
    return near, low_ctr


def table(title: str, rows: list[dict], limit: int, with_baseline: bool = False) -> None:
    print(f"\n## {title} ({len(rows)} rows, showing up to {limit})\n")
    if not rows:
        print("None found with these thresholds.")
        return
    head = "| Query or page | Clicks | Impressions | CTR | Position |"
    rule = "| --- | ---: | ---: | ---: | ---: |"
    if with_baseline:
        head += " Band CTR |"
        rule += " ---: |"
    print(head)
    print(rule)
    for r in rows[:limit]:
        line = (
            f"| {r['key']} | {r['clicks']:.0f} | {r['impressions']:.0f} "
            f"| {r['ctr']:.1%} | {r['position']:.1f} |"
        )
        if with_baseline:
            line += f" {r['baseline']:.1%} |"
        print(line)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="Queries.csv or Pages.csv from a Performance export")
    parser.add_argument("--min-impressions", type=float, default=100, help="ignore rows below this (default 100)")
    parser.add_argument(
        "--ctr-ratio", type=float, default=0.5,
        help="flag rows whose CTR is below this share of the file's CTR for the same position band (default 0.5)",
    )
    parser.add_argument("--limit", type=int, default=25, help="rows to show per table (default 25)")
    args = parser.parse_args()
    if not args.csv.is_file():
        parser.error(f"file not found: {args.csv}")

    rows = load(args.csv)
    near, low_ctr = analyze(rows, args.min_impressions, args.ctr_ratio)
    print(f"# Search Console opportunities: {args.csv.name}")
    print(f"\n{len(rows)} rows read; thresholds: impressions >= {args.min_impressions:g}, CTR ratio {args.ctr_ratio:g}.")
    table("Near page one (average position 4-20)", near, args.limit)
    table("Low CTR for their position band", low_ctr, args.limit, with_baseline=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

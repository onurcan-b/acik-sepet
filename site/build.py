"""Publish only the project's derived indices and compact quality diagnostics."""
from __future__ import annotations

import argparse
import csv
import json
import math
import shutil
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHARTS = ("category-heatmap", "movers", "quality", "retailers")
EVENTS = [
    {"date": "2026-12-22", "label": "2027 asgari ücret duyurusu",
     "source": "https://www.csgb.gov.tr/cgm/tr/haberler/22122026/"},
    {"date": "2027-01-01", "label": "Yeni asgari ücret yürürlükte",
     "source": "https://www.csgb.gov.tr/cgm/tr/haberler/22122026/"},
]


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def number(value):
    try:
        n = float(value)
        return n if math.isfinite(n) else None
    except (ValueError, TypeError):
        return None


def day_before(day, days):
    return (date.fromisoformat(day) - timedelta(days=days)).isoformat()


def delta(new, old):
    return None if new is None or old is None or old <= 0 else (new / old - 1) * 100


def series_changes(rows, end, key, diagnostics):
    diag_key = "categories" if key == "group_id" else "types"
    freshness = {day: {item[key]: number(item.get("fresh_within_1_day_share"))
                       for item in health.get(diag_key, [])}
                 for day, health in diagnostics.items()}
    groups = {}
    for row in rows:
        groups.setdefault(row[key], {})[row["date"]] = row
    result = []
    for group, values in groups.items():
        current = values.get(end)
        if current is None:
            continue
        value = number(current.get("index"))
        fresh = freshness.get(end, {}).get(group)
        period_quality = {}
        for n in (1, 7, 30):
            earlier = freshness.get(day_before(end, n), {}).get(group)
            period_quality[str(n)] = ("unknown" if fresh is None or earlier is None
                                      else "limited" if min(fresh, earlier) < .9 else "recent")
        result.append({
            "id": group, "label": current["label"], "group": current.get("group"),
            "index": value, "coverage": number(current.get("coverage")),
            "comparison_quality": period_quality,
            "skus": number(current.get("skus")), "weight": number(current.get("weight")),
            "changes": {str(n): delta(value, number(values.get(day_before(end, n), {}).get("index")))
                        for n in (1, 7, 30)},
        })
    return result


def build(root, output):
    data = root / "data" / "v0.4"
    source = sorted(read_csv(data / "index.csv"), key=lambda row: row["date"])
    if not source:
        raise ValueError("No published index rows")
    by_date = {row["date"]: row for row in source}
    latest = source[-1]
    end, baseline = latest["date"], latest["baseline_date"]
    quality = json.loads((data / "quality.json").read_text(encoding="utf-8"))
    diagnostics = {row["date"]: row for row in quality.get("days", [])}
    attempt = json.loads((data / "collection-status.json").read_text(encoding="utf-8"))
    keep = ("coverage", "common_coverage", "fresh_within_1_day_share", "coverage_alert",
            "freshness_alert", "unavailable", "headline_types", "headline_skus", "collected_skus")
    # Include missing calendar dates rather than connecting across absent observations.
    start = date.fromisoformat(baseline)
    length = (date.fromisoformat(end) - start).days + 1
    series = []
    for offset in range(length):
        day = (start + timedelta(days=offset)).isoformat()
        row, health = by_date.get(day, {}), diagnostics.get(day, {})
        index = number(row.get("index"))
        series.append({"date": day, "index": index,
                       "coverage": number(row.get("coverage")),
                       "fresh": number(health.get("fresh_within_1_day_share")),
                       "unavailable": health.get("unavailable") is True})
    end_quality = diagnostics.get(end, {})
    categories = series_changes(read_csv(data / "category_indices.csv"), end, "group_id", diagnostics)
    products = series_changes(read_csv(data / "type_indices.csv"), end, "type_id", diagnostics)
    value = number(latest["index"])
    payload = {
        "baseline": baseline, "date": end, "series": series,
        "index": value, "coverage": number(latest.get("coverage")),
        "changes": {str(n): delta(value, number(by_date.get(day_before(end, n), {}).get("index")))
                    for n in (1, 7, 30)},
        "since": delta(value, number(by_date.get(baseline, {}).get("index"))),
        "quality": {key: end_quality.get(key) for key in keep},
        "attempt": {"status": attempt.get("status"), "checked_at": attempt.get("checked_at"),
                    "retained_count": len(attempt.get("retained_same_day_types", []))},
        "categories": categories, "products": products, "events": EVENTS,
    }
    output.mkdir(parents=True, exist_ok=True)
    for filename in ("index.html", "styles.css", "dashboard.js"):
        shutil.copyfile(root / "site" / "static" / filename, output / filename)
    (output / "data.json").write_text(json.dumps(payload, ensure_ascii=False, allow_nan=False,
                                                separators=(",", ":")) + "\n", encoding="utf-8")
    (output / "charts").mkdir(exist_ok=True)
    for chart in CHARTS:
        shutil.copyfile(root / "charts" / (chart + ".svg"), output / "charts" / (chart + ".svg"))
    (output / ".nojekyll").touch()
    print(f"Built {end}: {len(series)} days, {len(categories)} categories, {len(products)} product types")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    args = parser.parse_args()
    build(args.root, args.output)

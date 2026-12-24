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


def price_returns_payload(directory):
    """Allowlist counts and validate the common cohort; independent failure."""
    try:
        raw = json.loads((directory / "price_returns.json").read_text(encoding="utf-8"))
        as_of = date.fromisoformat(raw["as_of"])
        start = date.fromisoformat(raw["window_start"])
        if (as_of - start).days != 29:
            raise ValueError("Invalid event window")
        def count(value):
            if type(value) is not int or value < 0:
                raise ValueError("Invalid event count")
            return value
        total, eligible = count(raw["all_events"]), count(raw["eligible_events"])
        returned = {str(w): count(raw["return_counts"][str(w)]) for w in (7, 30, 60)}
        mature, sustained = count(raw["mature_events"]), count(raw["sustained_new_high_7d"])
        if not (0 <= returned["7"] <= returned["30"] <= returned["60"] <= eligible <= total
                and sustained <= mature <= eligible):
            raise ValueError("Inconsistent event cohort")
        return {"as_of": as_of.isoformat(), "window_start": start.isoformat(),
                "all_events": total, "eligible_events": eligible, "return_counts": returned,
                "mature_events": mature, "sustained_new_high_7d": sustained}
    except (OSError, ValueError, KeyError, TypeError):
        return None


def research_payload(directory):
    """Read only explicitly allowed aggregates from the independent research branch.

    Research failures must not block or alter the main published index.
    """
    if directory is None:
        return None
    directory = Path(directory)
    try:
        latest_file = json.loads((directory / "latest.json").read_text(encoding="utf-8"))
        quality = json.loads((directory / "quality.json").read_text(encoding="utf-8"))
        latest = latest_file["latest"]
        observed = date.fromisoformat(latest["as_of"]).isoformat()
        daily = read_csv(directory / "daily_repricing.csv")
        categories = read_csv(directory / "category_repricing.csv")
        if (latest_file.get("provisional") is not True or quality.get("date") != observed
                or not daily or daily[-1]["as_of"] != observed
                or not any(row["as_of"] == observed for row in categories)):
            raise ValueError("Inconsistent latest research observation")
        latest_fields = (
            "comparable_quotes", "category_coverage_pct", "up_frequency_pct",
            "down_frequency_pct", "unchanged_frequency_pct", "food_up_frequency_pct",
            "food_down_frequency_pct", "breadth_10pct_food_pct",
            "up_vs_prior_month_same_day_pp", "avg_increase_pct", "avg_decrease_pct",
        )
        result = {key: number(latest.get(key)) for key in latest_fields}
        comparison = latest.get("prior_month_comparison_date")
        result["comparison_date"] = date.fromisoformat(comparison).isoformat() if comparison else None
        result["date"] = observed
        result["price_returns"] = price_returns_payload(directory)
        result["series"] = [
            {"date": date.fromisoformat(row["as_of"]).isoformat(),
             "food_up": number(row.get("food_up_frequency_pct")),
             "food_down": number(row.get("food_down_frequency_pct")),
             "breadth": number(row.get("breadth_10pct_food_pct"))}
            for row in daily if row["as_of"] <= observed
        ]
        category_fields = ("comparable_quotes", "up_frequency_pct", "down_frequency_pct",
                           "avg_increase_pct", "avg_decrease_pct")
        result["categories"] = [
            {"label": row["label"], **{key: number(row.get(key)) for key in category_fields}}
            for row in categories if row["as_of"] == observed
        ]
        result["quality"] = {key: number(quality.get(key)) for key in (
            "matched_within_reasonableness_bounds", "large_moves_20pct_count",
            "large_moves_20pct_share", "outliers_excluded_by_bounds",
        )}
        # Reject missing or nonsensical headline frequencies, but allow a missing
        # prior-month comparison. Do not copy raw retailer IDs or research code.
        for key in ("up_frequency_pct", "down_frequency_pct", "unchanged_frequency_pct",
                    "food_up_frequency_pct", "food_down_frequency_pct", "breadth_10pct_food_pct"):
            value = result[key]
            if value is None or not 0 <= value <= 100:
                raise ValueError(f"Invalid research frequency: {key}")
        return result
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Research unavailable: {error}")
        return None


def build(root, output, research_dir=None):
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
        "research": research_payload(research_dir),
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
    parser.add_argument("--research-dir", type=Path, help="Independent branch aggregate output directory")
    args = parser.parse_args()
    build(args.root, args.output, args.research_dir)

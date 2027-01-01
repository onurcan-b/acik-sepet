"""Experimental, event-level price-return diagnostic; not an inflation index."""
from collections import defaultdict
from datetime import timedelta
import json

WINDOWS = (7, 30, 60)
EXCLUDED_GROUPS = {"fruit", "vegetables", "meat", "fish"}
EXCLUDED_TYPES = {"bread_white", "bread_toast", "bread_wholewheat", "icecream"}

def price_return_audit(observations):
    """Last 30 calendar days, common 60-day-history cohort for all windows.

    A return is a >=5% adjacent increase (observations <=3 days apart)
    matching an earlier observed price within 1%. Match only earlier days,
    before the lower quote. No assumption about promotion status.
    """
    as_of = max(observations)
    start = as_of - timedelta(days=29)
    series = defaultdict(list)
    for day, quotes in sorted(observations.items()):
        for key, (group, price) in quotes.items():
            if group not in EXCLUDED_GROUPS and key[0] not in EXCLUDED_TYPES:
                series[key].append((day, group, price))
    all_events = eligible = mature = sustained = 0
    return_counts = {str(w): 0 for w in WINDOWS}
    daily = defaultdict(lambda: {"all_events": 0, "eligible_events": 0,
                                 "return_7d": 0, "return_30d": 0, "return_60d": 0})
    for points in series.values():
        for i in range(1, len(points)):
            day, group, price = points[i]
            previous_day, previous_group, previous_price = points[i - 1]
            if day < start or group != previous_group or (day - previous_day).days > 3:
                continue
            if price / previous_price < 1.05 - 1e-10:
                continue
            all_events += 1
            date_key = day.isoformat()
            daily[date_key]["all_events"] += 1
            cutoff = day - timedelta(days=60)
            # All three windows use the same cohort. Require 45 of 60 days
            # and an observation within three days of the window's start.
            history = [(d, p) for d, g, p in points[:i]
                       if cutoff <= d < day and g == group]
            if len(history) < 45 or (history[0][0] - cutoff).days > 3:
                continue
            eligible += 1
            daily[date_key]["eligible_events"] += 1
            matches = [(day - d).days for d, p in history
                       if d < previous_day and abs(price / p - 1) <= 0.01 + 1e-10]
            lag = min(matches, default=61)
            for w in WINDOWS:
                if lag <= w:
                    return_counts[str(w)] += 1
                    daily[date_key][f"return_{w}d"] += 1
            # Separate strict persistence diagnostic. Require enough observed
            # follow-up, and count only new 60-day highs >1% above every
            # observed earlier quote, with no >2% decline over next seven days.
            follow = [(d, p) for d, g, p in points[i+1:]
                      if d <= day + timedelta(days=7) and g == group]
            if len(follow) >= 5 and follow[-1][0] == day + timedelta(days=7):
                mature += 1
                if price > max(p for _, p in history) * 1.01 and all(
                    p >= price * 0.98 for _, p in follow
                ):
                    sustained += 1
    return {
        "as_of": as_of.isoformat(), "window_start": start.isoformat(),
        "all_events": all_events, "eligible_events": eligible,
        "insufficient_history_events": all_events - eligible,
        "return_counts": return_counts,
        "return_shares_pct": {w: round(100*n/eligible, 3) if eligible else None
                              for w, n in return_counts.items()},
        "not_returned_60d": eligible - return_counts["60"],
        "mature_events": mature,
        "sustained_new_high_7d": sustained,
        "daily": [{"date": d, **v} for d, v in sorted(daily.items())],
        "note": "Unweighted event counts, not a CPI or confirmed promotions. "
                "A non-match does not establish a permanent price increase.",
    }

def write_price_return_audit(observations, output_dir):
    result = price_return_audit(observations)
    (output_dir / "price_returns.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result

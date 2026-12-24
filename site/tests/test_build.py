import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_pages", SITE / "build.py")
pages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pages)


class PageBuildTest(unittest.TestCase):
    def test_calendar_gaps_and_quality(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            data = root / "data" / "v0.4"
            data.mkdir(parents=True)
            (data / "index.csv").write_text(
                "date,index,coverage,baseline_date\n"
                "2026-09-05,100,1,2026-09-05\n"
                "2026-09-07,105,.89,2026-09-05\n", encoding="utf-8")
            (data / "category_indices.csv").write_text(
                "date,group_id,label,index,coverage,weight\n"
                '2026-09-05,bread,"Ekmek, tahıl",100,1,.8\n'
                '2026-09-07,bread,"Ekmek, tahıl",105,.9,.8\n'
                "2026-09-07,veg,Sebze,,.5,.2\n", encoding="utf-8")
            (data / "type_indices.csv").write_text(
                "date,type_id,label,group,index,coverage,skus\n"
                "2026-09-06,t,Dilim ekmek,bread,100,1,2\n"
                "2026-09-07,t,Dilim ekmek,bread,105,1,2\n", encoding="utf-8")
            (data / "quality.json").write_text(json.dumps({"days":[
                {"date":"2026-09-06","types":[{"type_id":"t","fresh_within_1_day_share":.7}]},
                {"date":"2026-09-07","coverage_alert":True,"fresh_within_1_day_share":1,
                 "headline_types":1,"headline_skus":2,"collected_skus":3,
                 "types":[{"type_id":"t","fresh_within_1_day_share":1,"raw_price":12}],
                 "source_observations":[{"depot_id":"do-not-publish"}]}
            ]}), encoding="utf-8")
            (data / "collection-status.json").write_text(json.dumps(
                {"status":"rejected","checked_at":"2026-09-08T10:00:00+03:00",
                 "errors":[{"private_detail":"not-copied"}]}), encoding="utf-8")
            import shutil
            shutil.copytree(SITE / "static", root / "site" / "static")
            (root / "charts").mkdir()
            for chart in pages.CHARTS:
                (root / "charts" / (chart + ".svg")).write_text("<svg/>", encoding="utf-8")
            out = root / "public"
            pages.build(root, out)
            raw = (out / "data.json").read_text(encoding="utf-8")
            payload = json.loads(raw)
            self.assertEqual(payload["series"][1]["date"],"2026-09-06")
            self.assertIsNone(payload["series"][1]["index"])
            self.assertIsNone(payload["changes"]["1"])
            self.assertAlmostEqual(payload["since"], 5)
            self.assertEqual(payload["categories"][0]["label"],"Ekmek, tahıl")
            self.assertIsNone(payload["categories"][1]["index"])
            self.assertAlmostEqual(payload["products"][0]["changes"]["1"],5)
            self.assertEqual(payload["products"][0]["comparison_quality"]["1"],"limited")
            self.assertEqual(payload["attempt"]["status"],"rejected")
            self.assertNotIn("do-not-publish",raw)
            self.assertNotIn("not-copied",raw)
            self.assertNotIn("raw_price",raw)
            self.assertTrue((out / "index.html").exists())


class ResearchBuildTest(unittest.TestCase):
    def test_only_aggregate_data_and_separate_dates(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            latest = {"provisional": True, "latest": {
                "as_of": "2026-12-22", "comparable_quotes": 120,
                "category_coverage_pct": 90, "up_frequency_pct": 25,
                "down_frequency_pct": 10, "unchanged_frequency_pct": 65,
                "food_up_frequency_pct": 27, "food_down_frequency_pct": 11,
                "breadth_10pct_food_pct": 70, "up_vs_prior_month_same_day_pp": 4,
                "prior_month_comparison_date": "2026-11-22",
                "raw_quotes": [{"store_key": "do-not-export"}],
            }}
            (root / "latest.json").write_text(json.dumps(latest), encoding="utf-8")
            (root / "quality.json").write_text(json.dumps({
                "date": "2026-12-22", "large_moves_20pct_count": 17,
                "matched_within_reasonableness_bounds": 100,
                "large_moves_20pct_share": 17, "by_retailer": {"private": 1},
            }), encoding="utf-8")
            (root / "daily_repricing.csv").write_text(
                "as_of,food_up_frequency_pct,food_down_frequency_pct,breadth_10pct_food_pct\n"
                "2026-11-22,23,19,80\n2026-12-22,27,11,70\n", encoding="utf-8")
            (root / "category_repricing.csv").write_text(
                "as_of,label,comparable_quotes,up_frequency_pct,down_frequency_pct,avg_increase_pct,avg_decrease_pct\n"
                "2026-12-22,Sebze,5,60,20,24,-3\n", encoding="utf-8")
            returns = {"as_of": "2026-12-22", "window_start": "2026-11-23",
                       "all_events": 100, "eligible_events": 80,
                       "return_counts": {"7": 30, "30": 40, "60": 50},
                       "mature_events": 60, "sustained_new_high_7d": 12,
                       "raw_quotes": "do-not-export"}
            (root / "price_returns.json").write_text(json.dumps(returns), encoding="utf-8")
            result = pages.research_payload(root)
            self.assertEqual(result["price_returns"]["return_counts"]["60"], 50)
            returns["return_counts"]["30"] = 20
            (root / "price_returns.json").write_text(json.dumps(returns), encoding="utf-8")
            self.assertIsNone(pages.research_payload(root)["price_returns"])
            self.assertEqual(result["date"], "2026-12-22")
            self.assertEqual(result["comparison_date"], "2026-11-22")
            self.assertEqual(result["categories"][0]["label"], "Sebze")
            self.assertEqual(result["series"][0]["food_up"], 23)
            self.assertEqual(result["quality"]["large_moves_20pct_count"], 17)
            encoded = json.dumps(result)
            self.assertNotIn("do-not-export", encoded)
            self.assertNotIn("by_retailer", encoded)
            latest["latest"]["food_up_frequency_pct"] = 101
            (root / "latest.json").write_text(json.dumps(latest), encoding="utf-8")
            self.assertIsNone(pages.research_payload(root))
            self.assertIsNone(pages.research_payload(None))
            self.assertIsNone(pages.research_payload(root / "absent"))


if __name__ == "__main__":
    unittest.main()

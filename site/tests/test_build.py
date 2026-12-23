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


if __name__ == "__main__":
    unittest.main()

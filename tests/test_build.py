import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

GROUPS = json.loads((ROOT / "ryhmat.json").read_text(encoding="utf-8"))["ryhmat"]


class BuildTest(unittest.TestCase):
    def setUp(self):
        text = (ROOT / "tests" / "sample.ics").read_text(encoding="utf-8")
        self.recs = build.to_records(build.parse_ics(text), GROUPS)

    def test_count_and_order(self):
        self.assertEqual([r["d"] for r in self.recs],
                         ["2027-12-19", "2027-12-19", "2027-12-20", "2027-12-22"])

    def test_times_in_helsinki(self):
        self.assertEqual((self.recs[0]["s"], self.recs[0]["e"]), ("10:00", "12:00"))
        self.assertEqual((self.recs[1]["s"], self.recs[1]["e"]), ("18:30", "20:30"))
        self.assertEqual(self.recs[2]["s"], "")  # koko päivän tapahtuma

    def test_groups_and_types(self):
        self.assertEqual([r["g"] for r in self.recs],
                         ["T2014", "2014 valkoinen", "2016 sininen", "Uusi ryhmä 2020"])
        self.assertEqual([r["t"] for r in self.recs],
                         ["Ottelu", "Harjoitusottelu", "Turnaus", "Ottelu"])
        self.assertTrue(self.recs[3]["x"])

    def test_place(self):
        self.assertEqual(self.recs[0]["p"], "Esimerkkiareena")
        self.assertEqual(self.recs[0]["a"], "Esimerkkiareena, Esimerkkitie 1, Nummela")

    def test_personal_data_removed(self):
        blob = json.dumps(self.recs, ensure_ascii=False)
        for bad in ("040 123 4567", "testi@example.com", "Matti", "Liisa", "myclub", "token"):
            self.assertNotIn(bad, blob)
        self.assertIn("Paikalla 9:15.", self.recs[0]["i"])
        self.assertIn("https://tulospalvelu.example.fi/ottelu/1", self.recs[0]["i"])

    def test_colors(self):
        colors = build.group_colors(self.recs, GROUPS)
        self.assertEqual(colors["T2014"], "#58B0E8")
        self.assertIn("Uusi ryhmä 2020", colors)

    def test_render(self):
        import datetime as dt
        page = build.render(self.recs, build.group_colors(self.recs, GROUPS),
                            dt.datetime(2027, 12, 4, 9, 5, tzinfo=build.TZ))
        self.assertIn("päivitetty 4.12.2027 klo 09:05", page)
        self.assertNotIn("/*DATA*/null", page)


if __name__ == "__main__":
    unittest.main()

"""Check historical CNN judgments independently of the private documents."""

import unittest
from collections import Counter
from datetime import date, timedelta

from cnn_history import read, recover, update


class HistoricalCNN(unittest.TestCase):
    def test_inventory(self):
        starts = {r["show"]: r["start"] for r in read("cnn_backfiles.csv")}
        rows = read("cnn_history.csv")
        for r in rows:
            self.assertEqual(r["start"], starts[r["show"]])
            self.assertEqual(int(r["in_range"]), int(r["date"] >= r["start"]))
            if r["decision"] in ("handoff", "other_program", "overnight"):
                self.assertTrue(r["cnn_page"])
            if r["decision"] == "overnight":
                d = date.fromisoformat(r["date"]) + timedelta(days=1)
                self.assertEqual(r["show"], "lkl")
                self.assertNotIn(r["next_evening"], r["overnight"].split("|"))
                for url in [r["next_evening"], *r["overnight"].split("|")]:
                    self.assertIn(d.strftime("/%y%m/%d/lkl."), url)
        self.assertEqual(sum(int(r["in_range"]) for r in rows), 248)
        self.assertEqual(
            Counter(r["decision"] for r in rows),
            dict(
                lookup=215,
                handoff=11,
                overnight=8,
                other_program=10,
                before_start=35,
                recovered=5,
            ),
        )

    def test_controls(self):
        rows = read("cnn_dobbs.csv")
        matches = [r for r in rows if r["same"]]
        good = [
            r
            for r in matches
            if int(r["same"]) >= 0.97 * int(r["phrases"])
            and int(r["same"]) > int(r["control"])
        ]
        self.assertEqual((len(rows), len(matches), len(good)), (351, 346, 345))
        self.assertEqual(
            {r["date"] for r in matches}, {r["date"] for r in good}
        )
        self.assertEqual(len({r["date"] for r in good}), 277)
        self.assertEqual(
            [r["record"] for r in matches if r not in good],
            ["0FEC86CB60B04556"],
        )

    def test_baseline_and_bad_dates(self):
        rows = read("cnn_history.csv")
        original = read("cnn_open.csv")
        scores = read("cnn_dobbs.csv")
        gains = recover(rows, original, scores)
        self.assertEqual(gains, {("ldt", "2003"): 1, ("ldt", "2004"): 4})
        results = update(read("cnn_sources.csv"), gains)
        self.assertEqual(
            [{k: str(v) for k, v in r.items()} for r in results],
            read("cnn_history_years.csv"),
        )
        for r in results:
            self.assertEqual(
                r["scheduled"],
                r["supported"] + r["unresolved"] + r["preemption"],
            )
        self.assertEqual(
            [
                sum(r[k] for r in results)
                for k in ("scheduled", "supported", "unresolved")
            ],
            [39391, 37621, 1762],
        )
        with self.assertRaises(ValueError):
            recover(rows + rows[:1], original, scores)
        next(r for r in rows if r["record"])[
            "spoken_date"
        ] = "Tuesday, November 11"
        with self.assertRaises(ValueError):
            recover(rows, original, scores)

    def test_exports(self):
        rows = read("cnn_newsbank_inventory.csv")
        self.assertEqual(len({(r["export"], r["show"]) for r in rows}), 18)
        self.assertEqual(
            [
                (r["export"], r["show"], r["target_dates"])
                for r in rows
                if int(r["target_dates"])
            ],
            [("fn", "ldt", "5")],
        )
        self.assertEqual(
            {
                r["record"]
                for r in read("cnn_history.csv")
                if r["decision"] == "recovered"
            },
            {r["record"] for r in read("cnn_dobbs.csv") if not r["same"]},
        )

    def test_requests(self):
        rows = read("cnn_newsbank_requests.csv")
        self.assertEqual(len(rows), 11)
        self.assertEqual(
            {(r["date_et"], r["evidence"]) for r in rows},
            {
                (r["date"], r["cnn_page"])
                for r in read("cnn_history.csv")
                if r["decision"] == "handoff"
            },
        )

"""Check the 11 CNN decisions, including false positives and mirror copies."""

import unittest
from collections import Counter

from cnn_handoffs import build, gains, key, read


class Handoffs(unittest.TestCase):
    def setUp(self):
        self.review = read("handoffs")
        self.archive = read("handoff_archive")
        self.caps = read("handoff_captions")

    def credit(self, archive):
        return gains(read("history"), self.review, archive, self.caps)

    def test_mirrors_and_midnight(self):
        self.assertEqual(len(self.archive), 4)
        self.assertEqual(len({r["sha256"] for r in self.archive}), 2)
        self.assertEqual(self.credit(self.archive), {("lkl", "2004"): 1})
        with self.assertRaises(ValueError):
            self.credit([a for a in self.archive if a["time_et"] == "00:00"])
        with self.assertRaises(ValueError):
            self.credit([dict(a, show="acd") for a in self.archive])

    def test_labels_do_not_earn_credit(self):
        search = read("handoff_search")
        self.assertEqual(
            Counter(map(key, search)), Counter(map(key, self.review))
        )
        self.assertEqual(
            Counter(r["decision"] for r in self.review),
            dict(
                priority=2, lookup=3, alternative=4, ambiguous=1, recovered=1
            ),
        )
        self.assertEqual(len({r["sha256"] for r in self.caps}), 16)
        self.assertEqual(
            Counter(r["date"] for r in self.caps),
            {
                r["date"]: int(r["lacc_hours"])
                for r in search
                if int(r["lacc_hours"])
            },
        )
        for r in search:
            if r["show"] == "acd" and r["date"].startswith("2004"):
                self.assertEqual(r["vandy_label"], "Anderson Cooper 360")
                self.assertIn("Aaron Brown", r["vandy_opening"])
        repeat = next(
            r
            for r in self.caps
            if r["date"] == "2007-12-24" and r["time_et"] == "23:00"
        )
        self.assertEqual(
            (repeat["label"], repeat["shared"], repeat["other_shared"]),
            ("Anderson_Cooper_360", "22", "5063"),
        )
        self.review[-1]["decision"] = "recovered"
        with self.assertRaises(ValueError):
            self.credit(self.archive)

    def test_calendar_and_requests(self):
        results = build()
        for name, rows in results.items():
            self.assertEqual(read(name), rows)
        self.assertEqual(
            [r["date_et"] for r in results["domestic_requests"]],
            [
                "2004-05-11",
                "2004-10-08",
                "2004-01-29",
                "2004-05-20",
                "2004-12-24",
            ],
        )
        years = results["handoffs_years"]
        before = read("history_years")
        self.assertEqual(len(years), len(before))
        for a, b in zip(before, years):
            for field in (
                "show",
                "year",
                "scheduled",
                "prior",
                "newsbank",
                "preemption",
            ):
                self.assertEqual(a[field], b[field])
            extra = int((a["show"], a["year"]) == ("lkl", "2004"))
            self.assertEqual(int(b["supported"]), int(a["supported"]) + extra)
            self.assertEqual(
                int(b["unresolved"]), int(a["unresolved"]) - extra
            )
            self.assertEqual(
                sum(
                    int(b[k])
                    for k in ("supported", "preemption", "unresolved")
                ),
                int(b["scheduled"]),
            )
        self.assertEqual(
            [
                sum(int(r[k]) for r in years)
                for k in ("scheduled", "supported", "preemption", "unresolved")
            ],
            [39391, 37622, 8, 1761],
        )

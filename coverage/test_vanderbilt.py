"""Reconcile Vanderbilt counts against the date-level evidence."""

import csv
import unittest
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path


def rows(name):
    with (Path(__file__).parent / ("vanderbilt_" + name + ".csv")).open() as f:
        return list(csv.DictReader(f))


class Vanderbilt(unittest.TestCase):
    def test_years(self):
        dates = rows("days")
        start, end = date(2004, 1, 1), date(2025, 4, 30)
        expected = {
            (n, str(start + timedelta(days=i)))
            for n in ("CNN", "FNC")
            for i in range((end - start).days + 1)
        }
        yearly = rows("years")
        self.assertEqual(len(dates), len(expected))
        self.assertEqual({(r["network"], r["date"]) for r in dates}, expected)
        totals = defaultdict(Counter)
        for r in dates:
            t = totals[r["network"], r["date"][:4]]
            for k in list(yearly[0])[2:]:
                if r[k] != "":
                    t[k] += int(r[k])
            if r["both"] != "":
                self.assertEqual(
                    int(r["nightly"]), int(r["both"]) + int(r["calendar_only"])
                )
                self.assertEqual(
                    int(r["recent"]), int(r["both"]) + int(r["export_only"])
                )
        self.assertEqual(len(yearly), len(totals))
        for r in yearly:
            t = totals.pop((r["network"], r["year"]))
            self.assertEqual(
                t, {k: int(v) for k, v in list(r.items())[2:] if v != ""}
            )
        f = [r for r in dates if r["panel"] == "1"]
        self.assertEqual(len(f), 1096)
        self.assertEqual(
            [
                sum(int(r[k]) for r in f)
                for k in (
                    "recent",
                    "compared",
                    "controlled",
                    "match",
                    "stronger",
                )
            ],
            [560, 390, 385, 382, 379],
        )
        weekends = [
            r
            for r in f
            if r["panel_show"] == "fox-report" and r["match"] == "1"
        ]
        self.assertEqual(len(weekends), 153)
        self.assertEqual(
            {r["calendar_titles"] for r in weekends},
            {"Special Report with Bret Baier"},
        )

    def test_historical(self):
        sample = [
            r
            for r in rows("historical_check")
            if r["scheduled"] == "1" and "2010" <= r["date"] < "2014"
        ]
        self.assertEqual(len(sample), 1399)
        accepted = [r for r in sample if int(r["accepted"])]
        self.assertEqual(len(accepted), 1081)
        self.assertEqual(sum(int(r["descriptions"]) > 0 for r in accepted), 11)
        only = [r for r in accepted if r["expected_slot"] == "0"]
        self.assertEqual(sum(int(r["descriptions"]) for r in only), 0)
        self.assertEqual(
            Counter(r["result"] for r in only),
            {"ucla": 30, "other_airing": 1, "listing_only": 11},
        )

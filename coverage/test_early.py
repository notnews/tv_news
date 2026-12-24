"""Reconcile the dated page receipts and program-year totals."""

import unittest
from collections import defaultdict
from datetime import date

from early import here, key, read


class Early(unittest.TestCase):
    def test_schedule(self):
        old = {
            (r["show"], r["year"]): r for r in read(here / "fox_recovery.csv")
        }
        page_keys = defaultdict(set)
        links = set()
        parts = set()
        for r in read(here / "fox_early_pages.csv"):
            self.assertTrue(
                r["url"].startswith("https://www.foxnews.com/story/")
            )
            self.assertNotIn(r["url"], links)
            links.add(r["url"])
            loc = (key(r), r["part"])
            self.assertNotIn(loc, parts)
            parts.add(loc)
            page_keys[r["show"], r["date"][:4]].add(key(r))
            self.assertLess(r["date"], "2009-07-02")
            if r["date_basis"] == "notice":
                self.assertEqual(r["date"], r["printed"])
            elif r["date_basis"] == "headline_week":
                self.assertEqual(r["show"], "beltway-boys")
                self.assertEqual(date.fromisoformat(r["date"]).weekday(), 5)
            elif r["date_basis"] == "month_day":
                self.assertEqual(r["printed"], "")
            elif r["date_basis"] == "saturday_year":
                self.assertEqual(date.fromisoformat(r["date"]).weekday(), 5)
                self.assertEqual(r["date"][4:], r["printed"][4:])
            else:
                self.assertIn(r["date_basis"], ["correct_day", "correct_year"])
                self.assertEqual(r["date"], r["other_date"])
                self.assertGreaterEqual(
                    int(r["other_score"]),
                    max(50, 5 * int(r["runner_up_to_other"])),
                )
        totals = read(here / "fox_early.csv")
        for r in totals:
            k = r["show"], r["year"]
            base = old.pop(k)
            self.assertEqual(r["scheduled"], base["scheduled"])
            self.assertEqual(r["supported"], base["supported"])
            self.assertEqual(int(r["added"]), len(page_keys.pop(k, set())))
            self.assertEqual(
                int(r["updated"]), int(base["supported"]) + int(r["added"])
            )
            self.assertEqual(
                int(r["remaining"]), int(base["remaining"]) - int(r["added"])
            )
            self.assertLessEqual(
                int(r["with_record_open"]), int(r["with_record"])
            )
        self.assertFalse(old or page_keys)
        self.assertEqual(sum(int(r["early_gaps"]) for r in totals), 7281)
        self.assertEqual(sum(int(r["with_record"]) for r in totals), 1803)

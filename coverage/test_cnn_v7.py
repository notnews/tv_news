"""Check the published V7 judgments without downloading restricted text."""

import csv
import unittest
from collections import Counter, defaultdict

from build import HERE
from cnn_repair import half
from cnn_v7 import measure


def rows(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


class CNN(unittest.TestCase):
    def test_distinct_dates(self):
        choices = rows("cnn_review.csv")
        seen = set()
        groups = defaultdict(Counter)
        for r in choices:
            key = r["show"], r["date"]
            self.assertNotIn(key, seen)
            seen.add(key)
            self.assertTrue(r["page"] or r["recording"])
            self.assertIn(r["original"], ["empty", "notice", "absent"])
            kind = r["decision"]
            if kind == "other_code":
                self.assertNotEqual(r["show"], r["code"])
                self.assertIn("/date/" + r["date"] + "/", r["page"])
            if kind in {"caption", "supplement"}:
                self.assertGreater(int(r["caption_words"]), 2000)
                self.assertTrue(
                    r["recording"].startswith("https://archive.org/details/")
                )
            counts = groups[r["show"], r["date"][:4]]
            counts[kind] += 1
            if r["original"] == "notice" and kind != "preemption":
                counts["notice_with_text"] += 1
        totals = Counter()
        for r in rows("cnn_v7.csv"):
            g = groups.pop((r["show"], r["year"]), Counter())
            for col in [
                "other_code",
                "caption",
                "supplement",
                "preemption",
                "notice_with_text",
            ]:
                self.assertEqual(g[col], int(r[col]))
            self.assertEqual(
                int(r["supported"]),
                int(r["website"])
                + sum(g[k] for k in ("other_code", "caption", "supplement")),
            )
            self.assertEqual(
                int(r["scheduled"]),
                sum(
                    int(r[k])
                    for k in ("supported", "unresolved", "preemption")
                ),
            )
            totals.update(
                {k: int(v) for k, v in r.items() if k not in ["show", "year"]}
            )
        self.assertFalse(groups)
        self.assertEqual(
            [
                totals[k]
                for k in [
                    "scheduled",
                    "website",
                    "notice",
                    "notice_with_text",
                    "supported",
                    "preemption",
                ]
            ],
            [39391, 37485, 928, 28, 37555, 8],
        )
        with self.assertRaises(ValueError):
            measure(
                dict(
                    show="acd",
                    date="2022-01-01",
                    decision="caption",
                    with_text="1",
                    status="represented",
                )
            )

    def test_friday_leads(self):
        leads = rows("cnn_tonight.csv")
        self.assertEqual(len({r["date"] for r in leads}), 198)
        friday = [r for r in leads if r["friday"] == "1"]
        self.assertEqual(len(friday), 94)
        self.assertEqual(sum(r["slot"] == "other_label" for r in friday), 90)

    def test_halves(self):
        first = "\n".join(str(n) for n in range(100))
        self.assertEqual(half(first + " " + first.replace("\n", " ")), first)
        self.assertIsNone(half(first + " " + first.replace("99", "98")))
        self.assertIsNone(half("one two one two"))
        repairs = rows("cnn_repairs.csv")
        self.assertEqual(
            len({(r["source"], r["source_row"]) for r in repairs}), 404
        )
        copies = [r for r in repairs if r["action"] == "repeated_halves"]
        self.assertEqual(len(copies), 403)
        self.assertTrue(
            all(int(r["old_words"]) == 2 * int(r["words"]) for r in copies)
        )
        self.assertEqual(sum(int(r["words"]) for r in copies), 1862643)

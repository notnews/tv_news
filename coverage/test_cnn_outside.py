"""Check CNN page decisions separately from the calendar."""

import unittest
from collections import Counter
from math import comb

from cnn_outside import build, check, key, read


class OutsideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = read("outside_pages")
        cls.targets = read("wayback_candidates")
        cls.bykey = {key(r): r for r in cls.pages}

    def test_inventory(self):
        self.assertEqual(
            Counter(r["prior"] for r in self.targets),
            {"blank": 459, "unlisted": 1645},
        )
        self.assertEqual(len(self.bykey), 2104)
        check(self.targets, self.pages)
        self.assertFalse(
            set(self.bykey) & set(map(key, read("wayback_pages")))
        )
        with self.assertRaises(ValueError):
            check(self.targets, self.pages[:-1] + self.pages[:1])
        hashes = [r["sha256"] for r in self.pages if r["decision"] == "retain"]
        self.assertEqual(len(hashes), len(set(hashes)))

    def test_source_conflicts(self):
        r = self.bykey["2000-02-23", "itm", "00"]
        self.assertEqual(
            (r["decision"], r["other_show"], r["shared"], r["phrases"]),
            ("v7_overlap", "se", "7602", "7602"),
        )
        with self.assertRaises(ValueError):
            check([r], [dict(r, decision="retain")])
        bad = self.bykey["2001-03-05", "ltm", "03"]
        self.assertEqual(bad["decision"], "unclear_date")
        with self.assertRaises(ValueError):
            check([bad], [dict(bad, decision="retain")])

    def test_blank_days(self):
        days = read("outside_days")
        self.assertEqual(len(days), 13)
        self.assertEqual(sum(int(r["candidates"]) for r in days), 506)
        self.assertTrue(all(int(r["retained"]) > 0 for r in days))
        self.assertEqual(
            {r["date"] for r in days if not r["earlier_programs"]},
            {
                "2000-04-21",
                "2001-01-05",
                "2001-01-06",
                "2001-06-03",
                "2002-02-23",
            },
        )
        audit = read("outside_checks")
        self.assertEqual([r["date"] for r in audit], [r["date"] for r in days])
        for r in audit:
            self.assertEqual(comb(int(r["pages"]), 2), int(r["pairs"]))
            self.assertEqual(r["retrieved"], r["high_overlap"])

    def test_rebuild(self):
        for name, rows in build().items():
            expected = [{k: str(v) for k, v in r.items()} for r in rows]
            self.assertEqual(expected, read("outside_" + name))

    def test_title_patch(self):
        titles = read("outside_titles")
        self.assertEqual(len({r["url"] for r in titles}), 71)
        corrected = [r for r in titles if r["decision"] == "correct_title"]
        self.assertEqual(len(corrected), 31)
        self.assertEqual(len({r["text_sha256"] for r in corrected}), 16)
        for r in titles:
            if r["decision"] == "keep":
                self.assertEqual(r["host_marker"], "VAN JONES")
                self.assertEqual(r["program"], r["original_program"])
                continue
            page = self.bykey[r["date"], r["archived_code"], r["segment"]]
            self.assertEqual(r["ref"], page["ref"])
            self.assertEqual(page["decision"], "v7_overlap")
            self.assertEqual(page["program"], r["program"].upper())
            self.assertEqual(r["shared"], page["phrases"])
            self.assertEqual(r["same_tokens"], "1")
            self.assertEqual(r["host_marker"], "ROWE")

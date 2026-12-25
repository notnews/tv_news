"""Verify credited dates, page identity, noncredits and the frozen calendar."""

import unittest
from collections import Counter

from cnn_wayback import baseline, build, credits, key, read


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.pages = read("wayback_pages")
        self.search = read("wayback_gaps")

    def test_recovery(self):
        added = [r for r in self.pages if r["decision"] == "recovered"]
        self.assertEqual(len(added), 83)
        self.assertEqual(len({r["sha256"] for r in added}), 83)
        titles = {
            "ltm": "american morning",
            "acd": "anderson cooper 360",
            "lkl": "larry king live",
            "pzn": "paula zahn now",
        }
        for r in added:
            self.assertIn(titles[r["show"]], r["program"].lower())
            self.assertIn(
                "/"
                + r["date"][2:7].replace("-", "")
                + "/"
                + r["date"][8:]
                + "/"
                + r["show"]
                + "."
                + r["segment"]
                + ".html",
                r["ref"],
            )
        self.assertEqual(sum(int(r["words"]) for r in added), 182517)
        keys = set(map(key, added))
        self.assertEqual(
            Counter(show for d, show in keys), dict(ltm=4, acd=3, lkl=9, pzn=3)
        )
        self.assertNotIn(("2004-01-20", "lkl"), keys)
        self.assertEqual(
            sum(
                int(r["v7_pages_on_date"]) == 0
                for r in self.search
                if key(r) in keys
            ),
            12,
        )
        self.assertEqual(len(baseline()), 1761)

    def test_exclusions(self):
        dates = {key(r): r["decision"] for r in self.search}
        self.assertEqual(dates["2014-04-28", "cnnt"], "wrong_year")
        self.assertEqual(dates["2014-07-10", "cnnt"], "adjacent_copy")
        self.assertEqual(dates["2008-12-31", "acd"], "midnight_special")
        self.assertEqual(
            [(r["date"], int(r["shared"])) for r in read("airdate")],
            [("2014-04-28", 8), ("2015-04-28", 7250)],
        )
        self.assertEqual(
            sum(
                r["decision"] == "additional_page" and r["prior"] == "blank"
                for r in self.pages
            ),
            222,
        )
        self.assertEqual(
            Counter(
                r["notice_check"] for r in self.pages if r["prior"] == "notice"
            ),
            dict(control=20, large=10),
        )
        long_notices = [
            r
            for r in self.pages
            if r["prior"] == "notice" and int(r["words"]) >= 100
        ]
        self.assertEqual(
            [key(r) for r in long_notices],
            [("2023-07-03", "cg"), ("2024-08-01", "cg")],
        )
        self.assertTrue(all(r["open_date"] == "0" for r in long_notices))

    def test_reject_malformed_evidence(self):
        orig = baseline()
        with self.assertRaises(ValueError):
            credits(orig, self.search, self.pages + [self.pages[0]])
        with self.assertRaises(ValueError):
            credits(orig, self.search[:-1], self.pages)
        invalid = next(r for r in self.pages if r["decision"] == "recovered")
        invalid["aired_date"] = "2000-01-01"
        with self.assertRaises(ValueError):
            credits(orig, self.search, self.pages)

    def test_totals(self):
        after = build()
        self.assertEqual(after, read("wayback_years"))
        before = read("handoffs_years")
        self.assertEqual(len(after), len(before))
        for a, b in zip(before, after):
            for field in (
                "show",
                "year",
                "scheduled",
                "prior",
                "newsbank",
                "preemption",
                "wayback",
            ):
                self.assertEqual(a[field], b[field])
            n = int(b["archive_added"])
            self.assertEqual(int(b["supported"]), int(a["supported"]) + n)
            self.assertEqual(int(b["unresolved"]), int(a["unresolved"]) - n)
            self.assertEqual(
                sum(
                    int(b[k])
                    for k in ("supported", "unresolved", "preemption")
                ),
                int(b["scheduled"]),
            )
        self.assertEqual(
            [
                sum(int(r[k]) for r in after)
                for k in ("scheduled", "supported", "preemption", "unresolved")
            ],
            [39391, 37641, 8, 1742],
        )

    def test_reuse(self):
        pairs = read("wayback_pairs")
        self.assertEqual(len(pairs), 621)
        strong = [
            r
            for r in pairs
            if int(r["shared"])
            > min(int(r["phrases_a"]), int(r["phrases_b"])) / 2
        ]
        self.assertEqual([key(r) for r in strong], [("2009-08-18", "acd")])
        self.assertEqual(
            (strong[0]["time_a"], strong[0]["time_b"], strong[0]["shared"]),
            ("22:00", "23:00", "7256"),
        )

    def test_index(self):
        indices = read("wayback_index")
        self.assertEqual(len(set(x["prefix"] for x in indices)), 94)
        self.assertTrue(
            all(
                int(r["in_v7"]) <= int(r["keys"]) <= int(r["records"]) < 40000
                for r in indices
            )
        )
        remaining = read("wayback_candidates")
        self.assertEqual(
            len({(*key(r), r["segment"]) for r in remaining}), 2104
        )
        self.assertTrue(set(map(key, remaining)).isdisjoint(baseline()))

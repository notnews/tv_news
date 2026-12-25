"""Check CNN reuse judgments, caption evidence and page identity."""

import unittest
from collections import Counter

import cnn_repeats
import cnn_unmarked as review


def strings(rows):
    return [{k: str(v) for k, v in r.items()} for r in rows]


class ReuseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = {r["url"]: r for r in review.read("index")}
        cls.pairs = review.read("pairs")
        cls.pages = review.read("pages")

    def test_totals_and_keys(self):
        rows, same = review.build()
        self.assertEqual(strings(rows), self.pages)
        self.assertEqual(strings(same), review.read("same_day"))
        self.assertEqual(strings(review.summary(rows)), review.read("summary"))
        self.assertEqual(len(rows), 3365)
        self.assertEqual(len({r["url"] for r in rows}), 3365)
        self.assertEqual(sum(not r["already_flagged"] for r in rows), 1490)
        self.assertEqual(
            sum(r["decision"] == "likely_duplicate_posting" for r in same),
            1168,
        )
        self.assertTrue(
            all(
                r["other_date"] < r["date"]
                and self.index[r["url"]]["notice"] == "0"
                for r in rows
            )
        )
        self.assertEqual(
            Counter(r["match"] for r in rows if not r["already_flagged"]),
            {"near_copy": 1078, "same_words": 412},
        )

    def test_original_notices(self):
        known = {
            (r["url"], r["other_ref"])
            for r in cnn_repeats.read("repeats_pages")
            if r["source"] == "v7" and r["decision"] in cnn_repeats.COPIES
        }
        screened = {
            (r["url"], r["other_url"])
            for r in self.pairs
            if int(r["probes"]) >= 16
        }
        self.assertEqual(len(known), 1181)
        self.assertFalse(known - screened)
        self.assertEqual(review.alternatives(), review.read("alternatives"))
        self.assertEqual(len(review.alternatives()), 3)
        self.assertTrue(
            all(r["match"] == "near_copy" for r in review.alternatives())
        )

    def test_reject_one_way_overlap_or_reordered_words(self):
        r = next(p for p in self.pairs if p["match"] == "near_copy")
        a, b = self.index[r["other_url"]], self.index[r["url"]]
        for change in (
            dict(shared=0),
            dict(ordered=0),
            dict(phrases=2 * int(r["shared"])),
        ):
            with self.assertRaises(ValueError):
                review.relation(a, b, dict(r, **change))
        with self.assertRaises(ValueError):
            review.metadata(dict(b, text_sha256=""), (b["text_sha256"], {}))

    def test_conflicts_in_both_directions(self):
        pos, weak = review.receipts()
        conflicts = review.read("conflicts")
        pairs = {(r["url"], r["other_url"]) for r in self.pairs}
        for r in conflicts:
            u, v = r["url"], r["other_url"]
            self.assertTrue((u, v) in pairs or (v, u) in pairs)
            self.assertNotEqual(r["date"], r["other_date"])
            self.assertEqual(weak[u]["recording"], r["recording"])
            self.assertEqual(pos[v], r["other_evidence"])
        self.assertEqual(
            {r["date"] < r["other_date"] for r in conflicts}, {True, False}
        )
        (item,) = [
            r
            for r in conflicts
            if r["url"].endswith("cnc/date/2024-09-11/segment/07")
        ]
        self.assertEqual(item["shared"], "1")
        self.assertEqual(item["other_date"], "2024-12-31")
        u = item["url"]
        self.assertEqual(
            review.lookup()[u][1]["reuse_conflict_url"], item["other_url"]
        )

    def test_windows(self):
        windows = review.read("windows")
        keys = {(r["recording"], r["offset_seconds"]) for r in windows}
        self.assertEqual(len(keys), len(windows))
        self.assertEqual(
            keys,
            {
                (r["recording"], s)
                for r in review.read("conflicts")
                for s in ("0", "1800")
            },
        )
        for r in windows:
            self.assertLessEqual(int(r["shared"]), int(r["shared_any"]))
            self.assertLessEqual(int(r["shared_any"]), int(r["phrases"]))
            if r["decision"] in ("caption_candidate", "possible_addition"):
                self.assertTrue(r["code"])
                self.assertGreaterEqual(int(r["minutes"]), 25)
                self.assertGreaterEqual(int(r["phrases"]), 2000)
                self.assertLessEqual(
                    20 * int(r["shared_any"]), 3 * int(r["phrases"])
                )
        found = [
            r
            for r in windows
            if r["recording"].startswith("CNNW_20240911_170000")
        ]
        self.assertEqual([r["shared"] for r in found], ["3784", "1581"])
        self.assertEqual({r["decision"] for r in found}, {"existing_dialogue"})

    def test_advertised_evening_hour(self):
        (clock,) = review.read("clock")
        (morning,) = [
            r for r in review.read("recordings") if r["url"] == clock["url"]
        ]
        self.assertEqual((morning["shared"], clock["shared"]), ("2", "3448"))
        self.assertEqual(
            review.lookup()[clock["url"]][1]["reuse_time_proposed"], "20:00"
        )
        pos, _ = review.receipts()
        self.assertEqual(
            sum(
                r["first"] in pos and r["second"] in pos
                for r in review.read("sample")
            ),
            24,
        )

    def test_calendar_separation(self):
        panel = review.read("calendar")
        self.assertEqual(
            Counter(r["decision"] for r in panel),
            {"use_captions": 4, "review_segments": 27, "other_program": 5},
        )
        self.assertEqual(
            sum(int(r["narrow"]) + int(r["additional"]) for r in panel), 41
        )
        self.assertTrue(all(r["previously_supported"] == "1" for r in panel))
        rechecks = review.read("recheck")
        self.assertEqual(len(rechecks), 8)
        for r in rechecks:
            self.assertEqual(r["same_page"], r["phrases"])
            self.assertLess(int(r["caption_shared"]), 100)
        items = review.lookup()
        hits = [r for r in review.read("primary") if "/acd/" in r["url"]]
        self.assertEqual([r["shared"] for r in hits], ["13", "4292"])
        self.assertEqual(
            items[hits[0]["url"]][1]["reuse_date_proposed"], "2017-02-09"
        )

    def test_receipt_hours(self):
        expected = {r["url"]: r["utc"] for r in review.read("hours")}
        for r in review.read("recordings"):
            self.assertEqual(
                expected[r["url"]], r["recording"].split("_", 1)[1][:13]
            )
            self.assertLessEqual(
                int(r["shared"]),
                min(int(r["phrases"]), int(r["caption_phrases"])),
            )
        for r in review.read("lacc"):
            a = self.index[r["url"]]
            self.assertEqual(
                (r["date"], r["time_et"][:2]), (a["date"], a["time"][:2])
            )

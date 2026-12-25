"""Check the CNN dating audit without accessing dialogue."""

import unittest
from collections import Counter
from datetime import date

import cnn_dating as c


class Dating(unittest.TestCase):
    def test_control(self):
        v = c.read("validation")
        self.assertEqual(len(c.index(v)), 182)
        self.assertEqual(sum(r["proposal"] == r["observed"] for r in v), 100)
        same = [p for p in v if p["date"][4:] == p["observed"][4:]]
        self.assertEqual(len(same), 74)
        self.assertEqual(
            sum(
                p["observed"] in (p["proposal"], p["headline_date"])
                for p in same
            ),
            70,
        )
        self.assertFalse(c.index(v).keys() & c.lookup().keys())

    def test_decisions(self):
        rows = c.decisions()
        self.assertEqual(rows, c.read("decisions"))
        self.assertEqual(len(rows), 307)
        self.assertEqual(
            Counter(r["basis"] for r in rows if r["basis"]),
            dict(positive_control=1, recording=3, context=28),
        )
        for r in c.lookup().values():
            if not r["reviewed_date"]:
                self.assertTrue(r["version"])
                self.assertEqual(r["date"], "2005-07-28")
                continue
            self.assertNotEqual(
                date.fromisoformat(r["reviewed_date"]),
                date.fromisoformat(r["date"]),
            )
            self.assertTrue(r["evidence"])
            with self.assertRaises(ValueError):
                c.metadata(
                    dict(
                        url=r["url"], text_sha256="wrong", url_date=r["date"]
                    ),
                    r,
                )

    def test_recording_comparison(self):
        a = dict(phrases=5000, caption_phrases=3000, shared=5)
        b = dict(a, shared=1200)
        self.assertEqual(c.classify(a, b), "recording")
        self.assertEqual(c.classify(None, b), "alternative_only")
        self.assertEqual(
            c.classify(dict(a, caption_phrases=45), b), "alternative_only"
        )
        self.assertEqual(c.classify(b, b), "both")
        self.assertEqual(c.classify(b, a), "listed_supported")
        self.assertEqual(c.classify(a, dict(b, shared=999)), "undetermined")
        for r in c.read("recordings") + c.read("lead"):
            self.assertLessEqual(
                int(r["shared"]),
                min(int(r["phrases"]), int(r["caption_phrases"])),
            )

    def test_capture_evidence(self):
        r = dict(
            phrases=1000,
            archive_phrases=1000,
            shared=900,
            captured="20050422",
            proposal="2006-04-22",
        )
        self.assertEqual(c.comparison(r), "text_predates_proposal")
        self.assertEqual(c.comparison(dict(r, captured="20060422")), "similar")
        self.assertEqual(c.comparison(dict(r, phrases=2000)), "partial")
        self.assertEqual(c.comparison(dict(r, shared=1)), "different")
        self.assertEqual(
            c.comparison(dict(r, shared=0, phrases=0)), "insufficient"
        )
        for row in c.read("history"):
            self.assertEqual(c.comparison(row), row["comparison"])

    def test_versions(self):
        attempted = c.index(c.read("attempts"))
        h = c.index(c.read("history"))
        self.assertEqual(
            {u for u, p in attempted.items() if p["parsed"] == "1"}, set(h)
        )
        changed = {
            u
            for u, p in h.items()
            if int(p["shared"])
            < 0.2 * min(int(p["phrases"]), int(p["archive_phrases"]))
        }
        v = c.index(c.read("versions"))
        self.assertEqual(set(v), changed)
        self.assertEqual(len(v), 17)
        self.assertEqual(len(attempted), 431)
        self.assertEqual(len(h), len(attempted))
        heavy = {
            r["url"]
            for r in v.values()
            if int(r["same_day_shared"]) >= 0.4 * int(r["phrases"])
        }
        self.assertEqual(
            heavy,
            {"http://transcripts.cnn.com/TRANSCRIPTS/0601/17/sitroom.03.html"},
        )
        for u, p in v.items():
            self.assertEqual(p["date"], h[u]["date"])
            self.assertEqual(p["html_sha256"], h[u]["html_sha256"])
            self.assertEqual(c.lookup()[u]["version"], p["ref"])
            self.assertLess(int(p["same_day_shared"]), 0.5 * int(p["phrases"]))
            self.assertLess(int(p["v7_shared"]), 0.25 * int(p["phrases"]))
            date_review = c.lookup()[u]["reviewed_date"]
            if date_review:
                self.assertLess(h[u]["captured"], date_review.replace("-", ""))

    def test_calendar(self):
        rows = c.read("calendar")
        fixes = c.lookup()
        self.assertEqual(
            {(p["url"], p["side"]) for p in rows},
            {
                (u, k)
                for u in fixes
                for k in ("date", "reviewed_date")
                if fixes[u][k]
            },
        )
        for p in rows:
            self.assertEqual(p["date"], fixes[p["url"]][p["side"]])
            if p["scheduled"] == "1":
                self.assertEqual(p["represented"], "1")
                if p["side"] == "date":
                    self.assertGreater(int(p["transcripts"]), 1)

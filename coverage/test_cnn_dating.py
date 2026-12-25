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
        self.assertEqual(len(rows), 293)
        self.assertEqual(
            Counter(r["basis"] for r in rows if r["basis"]),
            dict(positive_control=1, recording=3, context=15),
        )
        for r in c.lookup().values():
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
        self.assertEqual(len(v), 3)
        for u, p in v.items():
            self.assertEqual(p["date"], h[u]["date"])
            self.assertEqual(p["html_sha256"], h[u]["html_sha256"])
            self.assertEqual(c.lookup()[u]["version"], p["ref"])
            self.assertLess(int(p["same_day_shared"]), 0.4 * int(p["phrases"]))
            self.assertLess(
                h[u]["captured"],
                c.lookup()[u]["reviewed_date"].replace("-", ""),
            )

    def test_calendar(self):
        rows = c.read("calendar")
        fixes = c.lookup()
        self.assertEqual(
            {(p["url"], p["side"]) for p in rows},
            {(u, k) for u in fixes for k in ("date", "reviewed_date")},
        )
        for p in rows:
            self.assertEqual(p["date"], fixes[p["url"]][p["side"]])
            if p["scheduled"] == "1":
                self.assertEqual(p["represented"], "1")
                if p["side"] == "date":
                    self.assertGreater(int(p["transcripts"]), 1)

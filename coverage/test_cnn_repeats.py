"""Exercise chronology, overlap, and independent evidence for CNN notices."""

import unittest
from collections import Counter

from cnn_repeats import STRONG, build, check, metadata, read


class RepeatTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = read("repeats_pages")
        cls.parts = read("repeats_parts")
        cls.notices = read("labels_encores")

    def test_rollup(self):
        counts = Counter(r["decision"] for r in self.pages)
        self.assertEqual(len(self.pages), 1302)
        self.assertEqual(sum(counts[k] for k in STRONG), 1255)
        self.assertEqual(counts["exact"], 507)
        self.assertEqual(counts["same_words"] + counts["near_copy"], 675)
        self.assertEqual(
            read("repeats_summary"),
            [{k: str(v) for k, v in row.items()} for row in build()],
        )
        self.assertEqual(
            sum(bool(metadata(r, r)["repeat_copy_of"]) for r in self.pages),
            1182,
        )

    def test_guardrails(self):
        def reject(pages, parts):
            with self.assertRaises(ValueError):
                check(pages, parts, self.notices)

        reject(self.pages + self.pages[:1], self.parts)
        first = self.pages[0]
        for change in (
            dict(other_date=first["date"]),
            dict(phrases="1"),
            dict(text_sha256=""),
            dict(decision="exact"),
        ):
            reject([dict(first, **change)] + self.pages[1:], self.parts)
        for change in (dict(added="1"), dict(other_date="2100-01-01")):
            reject(
                self.pages, [dict(self.parts[0], **change)] + self.parts[1:]
            )
        with self.assertRaises(ValueError):
            metadata(dict(first, text_sha256=""), first)

    def test_two_interviews_and_excerpt(self):
        table = {r["url"].split("TRANSCRIPTS/")[-1]: r for r in self.pages}
        a = table["0501/23/lkl.01.html"]
        self.assertEqual(a["decision"], "combined")
        self.assertEqual(
            [int(r["added"]) for r in self.parts if r["url"] == a["url"]],
            [8863, 8334],
        )
        b = table["0606/25/acd.01.html"]
        self.assertEqual(b["decision"], "excerpt")
        self.assertEqual(
            (b["shared"], b["phrases"], b["other_phrases"]),
            ("8785", "8802", "16429"),
        )
        for row in (a, b):
            self.assertIsNone(metadata(row, row)["repeat_copy_of"])

    def test_screen(self):
        checks = read("repeats_checks")
        hits = [
            r for r in checks if 5 * int(r["shared"]) >= 4 * int(r["phrases"])
        ]
        self.assertEqual(len(hits), 1037)
        self.assertTrue(all(r["retrieved"] == "1" for r in hits))
        self.assertEqual(
            [
                sum(
                    100 * int(r["combined"]) >= p * int(r["phrases"])
                    for r in self.pages
                    if not r["earlier_exact"]
                )
                for p in (70, 80, 90, 95)
            ],
            [754, 747, 717, 689],
        )

    def test_caption_exception(self):
        (row,) = [r for r in self.pages if r["caption_ref"]]
        self.assertEqual(row["decision"], "caption_confirmed")
        self.assertIsNone(metadata(row, row)["repeat_copy_of"])
        (snap,) = [
            r for r in read("repeats_archive") if r["url"] == row["url"]
        ]
        self.assertEqual(
            (snap["archive_words"], snap["v7_words"]), ("113", "113")
        )
        (match,) = [
            r
            for r in read("repeats_captions")
            if r["url"] == row["other_ref"]
            and row["caption_ref"].endswith("/" + r["recording"])
        ]
        self.assertEqual(
            (match["caption_words"], match["shared"]), ("9321", "4615")
        )
        windows = read("repeats_windows")
        self.assertEqual(
            [int(r["tenth"]) for r in windows], list(range(1, 11))
        )
        for r in windows:
            self.assertEqual(r["prior_url"], row["other_ref"])
            self.assertGreaterEqual(int(r["prior_shared"]), 315)
            self.assertLessEqual(int(r["control_shared"]), 44)

    def test_distinct_followup(self):
        (item,) = [
            r for r in self.pages if r["decision"] == "distinct_followup"
        ]
        self.assertIsNone(metadata(item, item)["repeat_copy_of"])
        pairs = [
            r
            for r in read("repeats_checks")
            if r["url"] == item["url"] and "/1005/" in r["other_ref"]
        ]
        self.assertEqual([r["shared"] for r in pairs], ["116", "116"])
        self.assertEqual(
            [r["shared"] for r in read("repeats_lacc")],
            ["4524", "1849", "3715"],
        )

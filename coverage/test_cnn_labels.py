"""Check page identities, evidence tiers and calendar sensitivity."""

import csv
import unittest
from collections import Counter
from pathlib import Path

from cnn_labels import DIRECT, index, read, resolve, summary


class LabelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.changes = index(read("changes"))

    def test_inventory(self):
        rows = read("inventory")
        self.assertEqual(sum(int(r["pages"]) for r in rows), 327612)
        self.assertEqual(len({r["code"] for r in rows if r["code"]}), 206)
        self.assertEqual(
            sum(int(r["pages"]) for r in rows if not r["code"]), 392
        )
        self.assertEqual(
            sum(int(r["pages"]) for r in rows if not r["program"]), 2612
        )
        self.assertEqual(len(self.changes), 14498)
        self.assertEqual(
            sum(r["basis"] in DIRECT for r in self.changes.values()), 9916
        )
        self.assertEqual(
            read("summary"),
            [{k: str(v) for k, v in row.items()} for row in summary()],
        )

    def test_identity_and_holds(self):
        for r in self.changes.values():
            page = dict(
                url=r["url"],
                program=r["original_program"],
                aired_time=r["time"],
                text_sha256=r["text_sha256"],
            )
            outcome = resolve(page, r)
            if r["basis"] in ("period", "review"):
                self.assertIsNone(outcome["program_supported"])
        with self.assertRaises(ValueError):
            resolve(dict(page, text_sha256="0" * 64), r)
        with self.assertRaises(ValueError):
            index([r, r])

    def test_source_witnesses(self):
        archive = {r["url"]: r for r in read("archive")}
        self.assertEqual(len(archive), 407)
        scores = {
            (r["url"], r["recording"]): int(r["shared"])
            for r in read("recordings")
        }
        for r in self.changes.values():
            if r["basis"] == "archive":
                witness = archive[r["url"]]
                self.assertEqual(witness["same_opening"], "1")
                self.assertEqual(witness["printed"], r["date"])
                self.assertEqual(witness["ref"], r["reference"])
            if r["basis"] == "recording":
                self.assertGreaterEqual(
                    scores[r["url"], r["reference"].split("/")[-1]], 900
                )
            if r["basis"] == "marker":
                self.assertTrue(r["marker"])
        times = [r for r in self.changes.values() if r["time_proposed"]]
        self.assertEqual(
            [(r["date"], r["time"], r["time_proposed"]) for r in times],
            [("2017-02-13", "16:00", "04:00")],
        )
        self.assertEqual(
            archive[
                "http://transcripts.cnn.com/show/cnnt/date/"
                "2021-05-17/segment/01"
            ]["heading"],
            "DON LEMON TONIGHT",
        )
        self.assertFalse(
            any(
                r["code"] == "cnnt" and r["date"] >= "2021-05-17"
                for r in self.changes.values()
            )
        )

    def test_pairs(self):
        same = {r["url"]: r for r in read("duplicates")}
        self.assertEqual(len({r["text_sha256"] for r in same.values()}), 614)
        for r in same.values():
            self.assertNotEqual(r["other_code"], r["code"])
            self.assertEqual(
                r["text_sha256"], same[r["other_url"]]["text_sha256"]
            )
        for r in read("similar"):
            self.assertNotEqual(r["code"], r["other_code"])
            self.assertGreaterEqual(
                10 * int(r["shared"]),
                9 * max(int(r["phrases"]), int(r["other_phrases"])),
            )
        self.assertEqual(
            sum(bool(r["earlier_exact"]) for r in read("encores")), 507
        )

    def test_calendar(self):
        rows = read("calendar")
        self.assertEqual(len({(r["date"], r["show"]) for r in rows}), 59)
        self.assertEqual(
            Counter(r["decision"] for r in rows),
            dict(retain=49, repeat=3, special=3, other_program=4),
        )
        remove = [r for r in rows if r["decision"] == "other_program"]
        for r in remove:
            urls = r["urls"].split()
            self.assertEqual(len(urls), int(r["pages"]))
            self.assertTrue(
                all(self.changes[u]["basis"] == "recording" for u in urls)
            )
        with Path(__file__).with_name("cnn_wayback_years.csv").open() as f:
            baseline = list(csv.DictReader(f))
        self.assertEqual(sum(int(r["scheduled"]) for r in baseline), 39391)
        self.assertEqual(
            sum(int(r["supported"]) for r in baseline) - len(remove), 37637
        )

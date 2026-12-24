import csv
import unittest

from build import HERE
from recovery import audit, recovery


class RecoveryTests(unittest.TestCase):
    def test_years(self):
        with (HERE / "fox_recovery.csv").open(encoding="utf-8") as f:
            rows = [
                {k: v if k == "show" else int(v) for k, v in r.items()}
                for r in csv.DictReader(f)
            ]
        audit(rows)
        for row in rows:
            self.assertLessEqual(row["extended_website"], row["reading"])
            self.assertEqual(
                row["reading"]
                + row["archive_added"]
                + row["ucla_added"]
                + row["other_airing_added"],
                row["supported"],
            )
            self.assertLessEqual(row["episode_added"], row["remaining"])
            self.assertEqual(
                row["supported"] + row["remaining"], row["scheduled"]
            )

    def test_episode_only(self):
        row = dict(
            result="empty",
            caption_status="empty",
            inventory="1",
            extended_website="0",
            document_judgment="repeat_covered",
        )
        counts = recovery(row)
        self.assertEqual(counts["supported"], 0)
        self.assertEqual(counts["held_back"], 1)
        self.assertEqual(counts["episode_added"], 1)
        self.assertEqual(counts["unusable"], 1)
        row["result"] = "unrecognized"
        with self.assertRaises(ValueError):
            recovery(row)
        row["result"] = "reading"
        self.assertEqual(recovery(row)["episode_added"], 0)

    def test_weak_evidence(self):
        for result in ["label_only", "stems_only", "abstract_only"]:
            row = dict(
                result=result,
                caption_status="",
                inventory="0",
                extended_website="0",
                document_judgment="",
            )
            self.assertEqual(recovery(row)["supported"], 0)

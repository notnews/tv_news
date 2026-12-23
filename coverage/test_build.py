import csv
import unittest

from build import HERE, aggregate, cnn, fox


class CoverageTests(unittest.TestCase):
    def test_tables(self):
        for name, totals in [
            ("cnn", [9845, 372, 9473, 9070, 11, 9081]),
            ("fox_news", [46744, 22870, 5540, 2059, 30469]),
        ]:
            with (HERE / f"{name}.csv").open() as f:
                reader = csv.DictReader(f)
                keys = reader.fieldnames[2:]
                rows = list(reader)
            self.assertEqual(
                len(rows), len({(r["show"], r["year"]) for r in rows})
            )
            self.assertEqual(
                [sum(int(r[k]) for r in rows) for k in keys], totals
            )
            for row in rows:
                n, a, b, c, *rest = [int(row[k]) for k in keys]
                if name == "cnn":
                    self.assertEqual(n - a, b)
                    self.assertEqual(c + rest[0], rest[1])
                    self.assertLessEqual(rest[1], b)
                else:
                    self.assertEqual(a + b + c, rest[0])
                    self.assertLessEqual(rest[0], n)

    def test_caption_overlap(self):
        row = dict(n_transcripts="0", slot_with_text="2", ucla_slot_text="1")
        self.assertEqual(fox(row)["archive_added"], 1)
        self.assertEqual(fox(row)["ucla_added"], 0)
        row["n_transcripts"] = "1"
        self.assertEqual(fox(row)["archive_added"], 0)

    def test_duplicate(self):
        row = dict(
            show="acd",
            date="2020-01-01",
            status="represented",
            supplement="0",
            restored="0",
        )
        with self.assertRaises(ValueError):
            aggregate([row, row], cnn)

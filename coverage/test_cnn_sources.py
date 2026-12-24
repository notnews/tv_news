"""Validate the published evidence without access to restricted dialogue."""

import unittest
from collections import Counter, defaultdict

from cnn_sources import key, read, signals, summarize


class CNNSources(unittest.TestCase):
    def test_receipts(self):
        seen = set()
        old = set(map(key, read("cnn_review.csv")))
        additions = defaultdict(set)
        for r in read("cnn_source_review.csv"):
            self.assertNotIn(key(r), old)
            self.assertNotIn(r["ref"], seen)
            seen.add(r["ref"])
            if r["decision"] == "text":
                self.assertTrue(r["reason"])
                self.assertGreater(int(r["words"]), 3000)
                self.assertIn(r["source"], ["ia", "ucla", "drive"])
                additions[key(r)].add(r["source"])
            if r["decision"] == "other_page":
                limit = max(100, int(r["phrases"]) / 5)
                self.assertGreaterEqual(int(r["shared"]), limit)
                self.assertLess(int(r["second"]), limit)
                self.assertGreater(int(r["shared"]), 5 * int(r["control"]))
                self.assertIn("transcripts.cnn.com/", r["page"])
        self.assertEqual(len(seen), 534)
        self.assertTrue(all(len(x) == 1 for x in additions.values()))
        self.assertEqual(len(additions), 61)
        self.assertNotIn(("2014-04-28", "cnnt"), additions)
        self.assertNotIn(("2015-03-03", "ath"), additions)
        self.assertEqual(additions["2015-09-03", "ebo"], {"drive"})

    def test_summary(self):
        evidence = signals(
            read("cnn_source_review.csv"), read("cnn_midday.csv")
        )
        rows = summarize(read("cnn_v7.csv"), evidence)
        self.assertEqual(
            [dict((k, str(v)) for k, v in r.items()) for r in rows],
            read("cnn_sources.csv"),
        )
        totals = Counter()
        for r in rows:
            self.assertEqual(
                r["scheduled"],
                r["supported"] + r["preemption"] + r["unresolved"],
            )
            self.assertEqual(
                r["unresolved"],
                r["remaining"]
                + r["friday_both"]
                + r["other_page"]
                + r["midday"],
            )
            totals.update({k: v for k, v in r.items() if isinstance(v, int)})
        self.assertEqual(
            totals,
            dict(
                scheduled=39391,
                prior=37555,
                ia=51,
                ucla=9,
                licensed=1,
                supported=37616,
                preemption=8,
                unresolved=1767,
                midday=335,
                friday_both=44,
                other_page=126,
                remaining=1262,
            ),
        )

    def test_midday(self):
        rows = read("cnn_midday.csv")
        self.assertEqual(len(set(map(key, rows))), 368)
        span = [r for r in rows if "2020-03-25" <= r["date"] <= "2021-04-16"]
        self.assertEqual(len(span), 276)
        self.assertEqual(
            sum("CNN_Newsroom" in r["recordings"] for r in span), 239
        )
        for r in span:
            self.assertGreaterEqual(int(r["words"]), 500)
            self.assertIn(r["date"], r["url"])
            self.assertLessEqual(set(r["code"].split("|")), {"cnr", "se"})

    def test_sources(self):
        news = read("cnn_newsbank.csv")
        self.assertEqual((len(news), len(set(map(key, news)))), (14, 9))
        for r in news:
            self.assertEqual(r["shared"], r["phrases"])
            self.assertIn("/" + r["show"] + ".", r["page"])
        matches = Counter()
        rows = read("cnn_vanderbilt.csv")
        self.assertEqual(len(rows), 1617)
        for r in rows:
            cutoff = max(80, 0.15 * int(r["phrases"]))
            best = int(r["shared"])
            passed = (
                bool(r["control_date"])
                and best >= cutoff > int(r["runner_up"])
                and best >= 5 * int(r["control"])
            )
            self.assertEqual(int(r["strong"]), int(passed))
            if passed and r["calendar"] == "Anderson Cooper 360":
                matches[r["code"]] += 1
        self.assertEqual(sum(matches.values()), 623)
        self.assertEqual(
            (matches["cnr"], matches["sitroom"], matches["acd"]),
            (385, 132, 98),
        )

    def test_backlog(self):
        rows = read("cnn_open.csv")
        self.assertEqual(len(rows), len(set(map(key, rows))))
        self.assertEqual(
            Counter(r["review"] for r in rows),
            dict(
                midday=335,
                friday_both=44,
                other_page=126,
                notice=558,
                absent=704,
            ),
        )
        self.assertFalse(
            set(map(key, rows))
            & {
                key(r)
                for r in read("cnn_source_review.csv")
                if r["decision"] == "text"
            }
        )
        totals = Counter((r["show"], r["date"][:4]) for r in rows)
        for r in read("cnn_sources.csv"):
            self.assertEqual(
                totals.pop((r["show"], r["year"]), 0), int(r["unresolved"])
            )
        self.assertFalse(totals)

    def test_dialogue(self):
        from cnn_dialogue import recording_scores, strong

        day = "2016-01-08"
        words = " ".join(str(n) for n in range(205))
        items = [("ia", day, "acd", "20:00", "example", words)]
        pages = {day: [dict(text=words)], "2016-01-01": [dict(text="old")]}
        row = recording_scores(day, items, pages.get)[0]
        self.assertEqual(row["shared"], 201)
        self.assertTrue(strong(row))
        self.assertFalse(strong(dict(row, control="")))
        self.assertFalse(strong(dict(row, control=66)))
        pages[day].append(dict(text=words))
        self.assertFalse(strong(recording_scores(day, items, pages.get)[0]))

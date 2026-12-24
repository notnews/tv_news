"""Check the reach of two sources against the frozen V3.5 Fox schedule."""

import sys
from collections import Counter
from datetime import date
from pathlib import Path

from early import key, read


def report(dates, inventory):
    rows = [
        r
        for r in dates
        if r["show"] == "fox-report" and r["date"] < "2009-07-02"
    ]
    start = "2006-09-29"
    prior = [r for r in rows if r["date"] < start]
    print(
        "Fox Report open before UCLA", sum(int(r["remaining"]) for r in prior)
    )
    ucla = read(inventory / "ucla_recordings.csv")
    text = [r for r in ucla if r["status"] == "text"]
    processed = [
        r for r in read(inventory / "lacc.csv") if int(r["with_text"])
    ]
    for weekend in (False, True):
        days = {
            r["date"]
            for r in rows
            if r["date"] >= start
            and (date.fromisoformat(r["date"]).weekday() >= 5) == weekend
        }
        original = [r for r in text if r["date"] in days]
        export = [r for r in processed if r["date"] in days]
        supported = {r["date"] for r in rows if r["supported"] == "1"} & days
        print(
            "Weekend" if weekend else "Weekday",
            "scheduled",
            len(days),
            "any original text",
            len({r["date"] for r in original}),
            "any processed text",
            len({r["date"] for r in export}),
            "Fox Report supported",
            len(supported),
            "open",
            len(days - supported),
        )
        if weekend:
            print(
                "Processed dates by label",
                Counter(
                    label
                    for _, label in {(r["date"], r["label"]) for r in export}
                ),
            )
            for r in original:
                if r["time_et"].startswith("19:"):
                    print(r["date"], r["time_et"], r["label"])


def leads(dates, early):
    gaps = {
        key(r)
        for r in dates
        if r["remaining"] == "1" and r["date"] < "2009-07-02"
    }
    records = [
        r for r in read(early / "newsbank_locators.csv") if key(r) in gaps
    ]
    targets = read(early / "newsbank_targets.csv")
    ids = {(key(r), r["record"]) for r in records}
    assert len(ids) == len(records)
    assert ids == {
        (key(r), i) for r in targets for i in r["record_ids"].split("|")
    }
    assert len(targets) == len({key(r) for r in records})
    # Two untitled items of the same length need separate lookups.
    groups = {
        (key(r), r["title"] or r["record"], r["reported_length"])
        for r in records
    }
    long = {key(r) for r in records if int(r["reported_length"]) >= 4000}
    assert long == {
        key(r) for r in targets if int(r["reported_length"]) >= 4000
    }
    print("Open dates", len(gaps), "with leads", len(targets))
    print("IDs", len(ids), "lookup groups", len(groups))
    print("All leads by year", Counter(r["date"][:4] for r in targets))
    print("Long leads by year", Counter(d[:4] for _, d in long))


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    panel = read(directory / "dates_with_early.csv")
    assert len(panel) == len(set(map(key, panel))) == 46744
    report(panel, Path(sys.argv[2]))
    leads(panel, directory)

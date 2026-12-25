"""Compare date nominations to the earlier caption audit and local calendar."""

import csv
from datetime import date

from frame import cov, private, read, root
from screen import records

primary = "http://transcripts.cnn.com/show/acd/date/2016-02-09/segment/01"


def inventory():
    labels = {
        r["url"]: r["other_date"]
        for r in read(cov / "cnn_unmarked_conflicts.csv")
    }
    labels[primary] = "2017-02-09"
    confirmed = {
        r["other_url"] for r in read(cov / "cnn_unmarked_conflicts.csv")
    }
    duplicates = {
        p
        for r in read(cov / "cnn_unmarked_pairs.csv")
        for p in [r["url"], r["other_url"]]
    }
    notices = {r["url"] for r in read(cov / "cnn_labels_encores.csv")}
    panel = {
        (r["date"], r["show"]): r
        for r in read(private / "cnn-wayback/cnn_archive_panel.csv")
    }
    with (root / "scores.csv").open() as f:
        for p, r in zip(records(), csv.DictReader(f), strict=True):
            assert p["rid"] == int(r["rid"]) and p["date"] == r["date"]
            if not r["day_first"] and p["ref"] not in labels:
                continue
            day = r["day_first"]
            gap = (
                (date.fromisoformat(day) - date.fromisoformat(r["date"])).days
                if day
                else None
            )
            s = p["show"].lower()
            yield dict(
                p,
                **{
                    k: int(r[k])
                    for k in (
                        "score",
                        "shows",
                        "first",
                        "n_first",
                        "second",
                        "n_second",
                    )
                },
                proposal=day,
                gap=gap,
                runner=r["day_second"],
                known=labels.get(p["ref"], ""),
                previous=p["ref"] in duplicates,
                notice=p["ref"] in notices,
                confirmed=p["ref"] in confirmed,
                scheduled=(p["date"], s) in panel,
                destination=(day, s) in panel
            )

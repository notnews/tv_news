"""Reconcile the CNN V7 calendar with page counts and reviewed additions."""

import csv
import sys
from collections import Counter
from datetime import date, timedelta
from io import TextIOWrapper
from pathlib import Path
from zipfile import ZipFile

from build import HERE, aggregate, save

CODES = {"ctn": "cnnt", "cton": "cnnt", "tlwjt": "cg"}
ADDITIONS = {"other_code", "supplement", "caption"}


def read(f):
    return list(csv.DictReader(f))


def zipped(archive, name):
    with archive.open(name) as f:
        return read(TextIOWrapper(f, encoding="utf-8"))


def key(r):
    return r["date"], r["show"]


def expected(z):
    keys = set()
    with ZipFile(z / "cnn-reproduction.zip") as archive:
        for name in ["periods.csv", "additional_periods.csv"]:
            rules = zipped(archive, "src/cnn_transcripts/" + name)
            for r in rules:
                d = date.fromisoformat(r["start"])
                while d <= date.fromisoformat(r["end"]):
                    weekdays = r.get("days", "weekday")
                    assert weekdays in {"weekday", "sunday"}
                    if (
                        d.weekday() < 5
                        if weekdays == "weekday"
                        else d.weekday() == 6
                    ):
                        k = (d.isoformat(), r["show"])
                        assert k not in keys
                        keys.add(k)
                    d += timedelta(days=1)
    return keys


def measure(row):
    source = row["decision"]
    site = int(row["with_text"])
    notice = int(row["status"] == "notice")
    if source and (site or source not in ADDITIONS | {"preemption"}):
        raise ValueError(key(row))
    added = int(source in ADDITIONS)
    return dict(
        scheduled=1,
        website=site,
        notice=notice,
        other_code=int(source == "other_code"),
        supplement=int(source == "supplement"),
        caption=int(source == "caption"),
        notice_with_text=notice * added,
        supported=site + added,
        preemption=int(source == "preemption"),
        unresolved=1 - site - added - int(source == "preemption"),
    )


def build(z, v6):
    import pyarrow.parquet as pq

    with (z / "cnn-dates.csv").open() as f:
        dates = read(f)
    with (HERE / "cnn_review.csv").open() as f:
        review = read(f)
    keys = {key(r) for r in dates}
    assert keys == expected(z) and len(keys) == len(dates) == 39391
    decisions = {key(r): r for r in review}
    assert len(decisions) == len(review) and decisions.keys() <= keys
    with ZipFile(v6) as archive:
        prior = zipped(archive, "coverage.csv")
        supplement = zipped(archive, "supplement.csv")
    assert len(prior) == 9845
    assert {key(r) for r in prior} == {
        key(r) for r in dates if r["basis"] == "v6"
    }
    assert {(key(r), r["recording"]) for r in supplement} == {
        (key(r), r["recording"].split("/")[-1])
        for r in review
        if r["decision"] == "supplement"
    }
    pages = Counter()
    index = set()
    cols = ["url_date", "code", "segment", "aired_time", "wordcount"]
    for b in pq.ParquetFile(z / "cnn-transcripts.parquet").iter_batches(
        columns=cols
    ):
        for d, c, g, t, n in zip(*(col.to_pylist() for col in b.columns)):
            if n > 0:
                pages[str(d), CODES.get(c, c)] += 1
                index.add((str(d), c, g, t))
    for r in dates:
        k = key(r)
        assert int(r["n_transcripts"]) == pages[k]
        assert int(r["with_text"]) == int(pages[k] > 0)
        choice = decisions.get(k)
        r["decision"] = ""
        if choice:
            assert choice["original"] == r["status"]
            r["decision"] = choice["decision"]
            if choice["page"] and choice["time_et"]:
                assert (
                    k[0],
                    choice["code"],
                    choice["segment"],
                    choice["time_et"],
                ) in index
    slots = {key(r): r for r in prior}
    leads = []
    for r in dates:
        if (
            r["show"] != "cnnt"
            or r["decision"]
            or r["status"] not in {"absent", "empty"}
        ):
            continue
        old = slots[key(r)]
        leads.append(
            dict(
                date=r["date"],
                friday=int(date.fromisoformat(r["date"]).weekday() == 4),
                hours_et=old["hours_et"],
                slot=old["slot"],
                matching_start=old["matching_start"],
                recording_ids=old["recording_ids"],
            )
        )
    save("cnn_tonight.csv", leads)
    totals = aggregate(dates, measure)
    save("cnn_v7.csv", totals)
    print({k: sum(r[k] for r in totals) for k in measure(dates[0])})


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))

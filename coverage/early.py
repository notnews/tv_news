"""Count the early Fox supplement against the frozen schedule and recovery."""

import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

here = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    with path.open("w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def key(r):
    return r["show"], r["date"]


def build(root, early):
    panel = read(root / "fox_panel.csv")
    baseline = {key(r): r for r in panel}
    assert len(baseline) == len(panel) == 46744
    gaps = {
        k
        for k, r in baseline.items()
        if r["remaining"] == "1" and k[1] < "2009-07-02"
    }
    assert len(gaps) == 7281
    refs = Counter(
        key(r) for r in read(early / "newsbank_locators.csv") if key(r) in gaps
    )
    parts = read(early / "early_selected.csv")
    assert len({r["sha256"] for r in parts}) == len(parts)
    decisions = {
        r["sha256"]: r
        for r in read(early / "early_review.csv")
        if r["decision"] == "add"
    }
    assert set(decisions) == {r["sha256"] for r in parts}
    linked = []
    added = set()
    confirmed = set()
    for r in parts:
        d = decisions[r["sha256"]]
        k = key(d)
        assert k in gaps and k == key(r)
        assert baseline[k]["result"] == d["baseline"]
        assert r["source_key"] == d["url"]
        assert int(r["words"]) == int(d["words"]) >= 100
        correction = d["check"].startswith("correct_")
        assert correction == (
            d["date_basis"] in {"correct_day", "correct_year"}
        )
        if correction:
            assert int(d["alternative"]) >= max(
                50, int(d["nearest_competitor"]) * 5
            )
        added.add(k)
        if correction or d["check"] == "corroborated":
            confirmed.add(k)
        linked.append(
            dict(
                show=k[0],
                date=k[1],
                part=r["part"],
                printed=d["printed"],
                date_basis=d["date_basis"],
                published=d["published"],
                words=d["words"],
                previous=d["baseline"],
                check=d["check"],
                notice_or_inferred_score=d["score"] if d["row"] else "",
                other_date=d["alternative_date"],
                other_score=d["alternative"] if d["alternative_date"] else "",
                runner_up_to_other=(
                    d["nearest_competitor"] if correction else ""
                ),
                url="https://www.foxnews.com" + d["url"],
            )
        )
    save(here / "fox_early_pages.csv", linked)
    by_year = defaultdict(Counter)
    for k, r in baseline.items():
        by_year[k[0], k[1][:4]].update(
            dict(
                scheduled=1,
                supported=int(r["supported"]),
                early_gaps=int(k in gaps),
                with_record=int(k in refs),
                added=int(k in added),
                corroborated=int(k in confirmed),
                with_record_open=int(k in refs and k not in added),
                updated=int(r["supported"]) + int(k in added),
                remaining=int(r["remaining"]) - int(k in added),
            )
        )
    original = read(here / "fox_recovery.csv")
    for r in original:
        group = by_year[r["show"], r["year"]]
        for k in ["scheduled", "supported"]:
            assert group[k] == int(r[k])
        assert group["updated"] + group["remaining"] == group["scheduled"]
    assert len(by_year) == len(original)
    save(
        here / "fox_early.csv",
        [dict(show=s, year=y, **v) for (s, y), v in sorted(by_year.items())],
    )
    print(sum(by_year.values(), Counter()), "parts", len(parts))


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))

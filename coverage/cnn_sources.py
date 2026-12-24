"""Count the later CNN review without changing the V7 schedule or decisions."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


def key(r):
    return r["date"], r["show"]


def signals(review, midday):
    """Keep contextual evidence distinct from accepted program text."""
    result = {}
    friday = defaultdict(set)
    for r in review:
        k = key(r)
        if r["decision"] == "other_page":
            if r["source"] == "friday":
                friday[k].add(r["hour"][:2])
            else:
                result[k] = "other_page"
    for k, hours in friday.items():
        if {"21", "22"} <= hours:
            result[k] = "friday_both"
    for r in midday:
        if r["url"]:
            result[key(r)] = "midday"
    for r in review:
        if r["decision"] == "text":
            result[key(r)] = r["source"]
    return result


def summarize(baseline, evidence):
    groups = defaultdict(Counter)
    for (day, show), kind in evidence.items():
        groups[show, day[:4]][kind] += 1
    rows = []
    for r in baseline:
        show, year = r["show"], r["year"]
        c = groups.pop((show, year), Counter())
        new = sum(c[k] for k in ("ia", "ucla", "drive"))
        other = c["midday"] + c["friday_both"] + c["other_page"]
        left = int(r["unresolved"]) - new
        if left < other:
            raise ValueError((show, year))
        rows.append(
            dict(
                show=show,
                year=year,
                scheduled=int(r["scheduled"]),
                prior=int(r["supported"]),
                ia=c["ia"],
                ucla=c["ucla"],
                licensed=c["drive"],
                supported=int(r["supported"]) + new,
                preemption=int(r["preemption"]),
                unresolved=left,
                midday=c["midday"],
                friday_both=c["friday_both"],
                other_page=c["other_page"],
                remaining=left - other,
            )
        )
    if groups:
        raise ValueError("Unexpected program or year")
    return rows


if __name__ == "__main__":
    evidence = signals(read("cnn_source_review.csv"), read("cnn_midday.csv"))
    rows = summarize(read("cnn_v7.csv"), evidence)
    with (HERE / "cnn_sources.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

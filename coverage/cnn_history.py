"""Reconcile the historical search with the earlier CNN review."""

import csv
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


def key(r):
    return r["date"], r["show"]


def recover(history, backlog, scores):
    expected = {
        key(r)
        for r in backlog
        if r["date"] < "2010" and r["review"] == "absent"
    }
    if len(history) != len(expected) or set(map(key, history)) != expected:
        raise ValueError(
            "The search must cover the original dates exactly once"
        )
    docs = {r["record"]: r for r in scores}
    if len(docs) != len(scores):
        raise ValueError("Repeated CNNfn record number")
    result = Counter()
    for r in history:
        if r["decision"] != "recovered":
            continue
        d, s = key(r)
        doc = docs[r["record"]]
        dt = date.fromisoformat(d)
        spoken = dt.strftime("%A, %B ") + str(dt.day)
        if (
            s != "ldt"
            or d != doc["date"]
            or doc["same"]
            or r["spoken_date"] != spoken
            or r["words"] != doc["words"]
            or int(doc["words"]) < 3000
            or max(int(doc[k]) for k in ("control", "best_other"))
            >= int(doc["phrases"]) * 0.2
        ):
            raise ValueError(f"Revisit the transcript for {d} {s}")
        result[s, d[:4]] += 1
    return result


def update(baseline, recovered):
    counts = recovered.copy()
    output = []
    for r in baseline:
        n = counts.pop((r["show"], r["year"]), 0)
        if n > int(r["remaining"]):
            raise ValueError("Excess recovery")
        output.append(
            dict(
                show=r["show"],
                year=r["year"],
                scheduled=int(r["scheduled"]),
                prior=int(r["supported"]),
                newsbank=n,
                supported=int(r["supported"]) + n,
                preemption=int(r["preemption"]),
                unresolved=int(r["unresolved"]) - n,
            )
        )
    if counts:
        raise ValueError("No baseline for a recovered date")
    return output


if __name__ == "__main__":
    gains = recover(
        read("cnn_history.csv"), read("cnn_open.csv"), read("cnn_dobbs.csv")
    )
    rows = update(read("cnn_sources.csv"), gains)
    with (HERE / "cnn_history_years.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=rows[0], lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)

    titles = {r["show"]: r["title"] for r in read("cnn_backfiles.csv")}
    with (HERE / "cnn_newsbank_requests.csv").open("w", newline="") as f:
        request = csv.writer(f, lineterminator="\n")
        request.writerow(["date_et", "network", "program", "evidence"])
        for r in read("cnn_history.csv"):
            if r["decision"] == "handoff":
                request.writerow(
                    [r["date"], "CNN", titles[r["show"]], r["cnn_page"]]
                )

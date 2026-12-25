"""Add verified archived CNN pages to the historical review by program-date."""

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / f"cnn_{name}.csv").open() as f:
        return list(csv.DictReader(f))


def key(row):
    return row["date"], row["show"]


def gains(history, decisions, captures, captions):
    targets = Counter(key(r) for r in history if r["decision"] == "handoff")
    if Counter(map(key, decisions)) != targets or set(targets.values()) != {1}:
        raise ValueError("Review every original handoff exactly once")

    pages = {(r["date"], r["time_et"]): r for r in captions}
    recovered = set()
    for r in decisions:
        d, show = key(r)
        decision = r["decision"]
        if decision == "recovered":
            # A midnight text alone would not confirm the evening handoff.
            if not any(
                key(a) == (d, show)
                and a["time_et"] == r["time_et"]
                and a["ref"] == r["receipt"]
                and a["segment"].split(".")[0] == show
                and int(a["words"]) > 0
                for a in captures
            ):
                raise ValueError(f"No matching archived program for {d}")
            recovered.add((d, show))
        elif decision in {"alternative", "ambiguous"}:
            cap = pages[d, r["time_et"]]
            if r["receipt"] not in cap["best_pages"].split("|"):
                raise ValueError(f"Check program evidence for {d}")
        elif decision not in {"lookup", "priority"}:
            raise ValueError(decision)
    if set(map(key, captures)) != recovered:
        raise ValueError("Review unmatched archived pages")
    return Counter((s, d[:4]) for d, s in recovered)


def update(baseline, changes):
    pending = changes.copy()
    output = []
    for row in baseline:
        n = pending.pop((row["show"], row["year"]), 0)
        if n > int(row["unresolved"]):
            raise ValueError("No open date for a recovered program")
        output.append(
            dict(
                row,
                wayback=str(n),
                supported=str(int(row["supported"]) + n),
                unresolved=str(int(row["unresolved"]) - n),
            )
        )
    if pending:
        raise ValueError("Recovery outside the calendar")
    return output


def build():
    decisions = read("handoffs")
    changes = gains(
        read("history"),
        decisions,
        read("handoff_archive"),
        read("handoff_captions"),
    )
    years = update(read("history_years"), changes)
    titles = {r["show"]: r["title"] for r in read("backfiles")}
    links = {key(r): r["handoff"] for r in read("handoff_search")}
    requests = [
        dict(
            date_et=r["date"],
            program=titles[r["show"]],
            time_et=r["time_et"],
            handoff=links[key(r)],
            receipt=r["receipt"],
            reason=r["reason"],
        )
        for group in ("priority", "lookup")
        for r in decisions
        if r["decision"] == group
    ]
    return {"handoffs_years": years, "domestic_requests": requests}


if __name__ == "__main__":
    for name, rows in build().items():
        with (HERE / f"cnn_{name}.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

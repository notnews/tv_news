"""Reconcile the archived CNN page decisions with the existing calendar."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / f"cnn_{name}.csv").open() as f:
        return list(csv.DictReader(f))


def key(r):
    return r["date"], r["show"]


def baseline():
    prior = read("open")
    done = {
        key(r)
        for r in read("history") + read("handoffs")
        if r["decision"] == "recovered"
    }
    return {key(r) for r in prior} - done


def credits(open_dates, search, pages):
    """An archived page never earns credit on a previously supported date."""
    if Counter(map(key, search)) != Counter(open_dates):
        raise ValueError("Missing or repeated program-date in the search")
    indexed = {key(r): r for r in search}
    seen = set()
    reviews = defaultdict(list)
    for r in pages:
        k = key(r)
        page = (*k, r["segment"])
        if page in seen or (k in open_dates) != bool(int(r["open_date"])):
            raise ValueError(f"Check page key or prior coverage for {page}")
        seen.add(page)
        if k in open_dates:
            reviews[k].append(r)
        if r["decision"] != "recovered":
            continue
        if (
            k not in open_dates
            or r["aired_date"] != r["date"]
            or not r["program"]
            or not r["time_et"]
            or r["zone"] != "ET"
            or not r["ref"].startswith("https://web.archive.org/web/")
            or len(r["sha256"]) != 64
            or int(r["words"]) < 100
            or int(r["shared"]) >= 0.8 * int(r["phrases"])
        ):
            raise ValueError(f"Check recovery evidence for {page}")
    gains = Counter()
    for k, r in indexed.items():
        refs = reviews[k]
        if not 0 <= len(refs) == int(r["checked"]) <= int(r["indexed"]):
            raise ValueError(f"Inconsistent page counts for {k}")
        if refs:
            if {p["decision"] for p in refs} != {r["decision"]} or r[
                "ref"
            ] not in {p["ref"] for p in refs}:
                raise ValueError(f"Check the dated judgment for {k}")
        elif r["decision"] != (
            "notice_screen" if int(r["indexed"]) else "no_index_match"
        ):
            raise ValueError(f"No replay evidence for {k}")
        if r["decision"] == "recovered":
            gains[r["show"], r["date"][:4]] += 1
    return gains


def update(years, changes):
    pending = changes.copy()
    result = []
    for r in years:
        n = pending.pop((r["show"], r["year"]), 0)
        if n > int(r["unresolved"]):
            raise ValueError("Recovery exceeds open dates")
        result.append(
            dict(
                r,
                archive_added=str(n),
                supported=str(int(r["supported"]) + n),
                unresolved=str(int(r["unresolved"]) - n),
            )
        )
    if pending:
        raise ValueError("Outside the release calendar")
    return result


def build():
    gains = credits(baseline(), read("wayback_gaps"), read("wayback_pages"))
    return update(read("handoffs_years"), gains)


if __name__ == "__main__":
    result = build()
    with (HERE / "cnn_wayback_years.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=result[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)

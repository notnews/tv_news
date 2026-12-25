"""Summarize archived CNN pages without changing the schedule."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
OVERLAP = {
    "v7": "v7_overlap",
    "prior": "prior_overlap",
    "archive": "batch_overlap",
}
HOLDS = {
    "date_conflict",
    "overnight",
    "metadata_review",
    "unclear_date",
    "excerpt",
    "notice",
    "blank",
    "unavailable",
    "parse_error",
}


def read(name):
    with (HERE / f"cnn_{name}.csv").open() as f:
        return list(csv.DictReader(f))


def key(r):
    return r["date"], r["show"], r["segment"]


def check(targets, pages):
    original = {key(r): r for r in targets}
    if len(original) != len(targets) or Counter(map(key, pages)) != Counter(
        original.keys()
    ):
        raise ValueError("Missing, repeated or unexpected page")
    retained = {r["ref"] for r in pages if r["decision"] == "retain"}
    for r in pages:
        k = key(r)
        if any(
            original[k][field] != r[field]
            for field in ("prior", "v7_pages_on_date")
        ):
            raise ValueError(f"Source record changed for {k}")
        decision = r["decision"]
        if decision in HOLDS:
            continue
        if (
            r["aired_date"] != r["date"]
            or not all(r[f] for f in ("program", "time", "zone"))
            or int(r["words"]) < 100
            or len(r["sha256"]) != 64
        ):
            raise ValueError(f"Missing or inconsistent page metadata for {k}")
        size = int(r["phrases"])
        shared = int(r["shared"] or 0)
        if not 0 <= shared <= size or not size:
            raise ValueError(f"Impossible overlap for {k}")
        if shared and (not r["other_ref"] or shared > int(r["other_phrases"])):
            raise ValueError(f"Missing or inconsistent comparison for {k}")
        if r["other_source"] == "archive" and (
            r["other_ref"] not in retained or r["other_ref"] == r["ref"]
        ):
            raise ValueError(f"Invalid comparison page for {k}")
        expected = (
            OVERLAP[r["other_source"]] if 5 * shared >= 4 * size else "retain"
        )
        if decision != expected:
            raise ValueError(f"Check reuse decision for {k}")


def summarize(items):
    kept = [r for r in items if r["decision"] == "retain"]
    reuse = sum(r["decision"] in OVERLAP.values() for r in items)
    return dict(
        candidates=len(items),
        retained=len(kept),
        overlap=reuse,
        held=len(items) - reuse - len(kept),
        retained_words=sum(int(r["words"]) for r in kept),
    )


def build():
    pages = read("outside_pages")
    check(read("wayback_candidates"), pages)
    prior = defaultdict(set)
    for r in read("wayback_pages"):
        if r["decision"] == "recovered":
            prior[r["date"]].add(r["show"])
    blank = defaultdict(list)
    codes = defaultdict(list)
    for r in pages:
        if int(r["v7_pages_on_date"]) == 0:
            blank[r["date"]].append(r)
        codes[r["show"], r["date"][:4]].append(r)
    days = [
        dict(
            date=d,
            earlier_programs=" ".join(sorted(prior[d])),
            **summarize(items),
        )
        for d, items in sorted(blank.items())
    ]
    years = []
    for (show, year), items in sorted(codes.items()):
        kept = [r for r in items if r["decision"] == "retain"]
        titles = Counter(r["program"] for r in items if r["program"])
        years.append(
            dict(
                show=show,
                year=year,
                most_common_heading=(
                    titles.most_common(1)[0][0] if titles else ""
                ),
                retained_dates=len({r["date"] for r in kept}),
                **summarize(items),
            )
        )
    return {"days": days, "codes": years}


if __name__ == "__main__":
    for name, rows in build().items():
        with (HERE / f"cnn_outside_{name}.csv").open("w") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

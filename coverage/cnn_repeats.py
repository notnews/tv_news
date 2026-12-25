"""Classify CNN encore notices separately from the airing calendar."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
STRONG = {
    "exact",
    "same_words",
    "near_copy",
    "excerpt",
    "edited",
    "combined",
    "caption_confirmed",
}


def read(name):
    with (HERE / f"cnn_{name}.csv").open() as f:
        return list(csv.DictReader(f))


def decision(r):
    n = int(r["phrases"])
    a = int(r["shared"])
    b = int(r["other_phrases"])
    combined = int(r["combined"])
    ordered = int(r["ordered"])
    if r["earlier_exact"]:
        return "exact"
    if r["caption_ref"] and r["url"].endswith("/1103/06/pmt.01.html"):
        return "caption_confirmed"
    if int(r["same_words"]):
        return "same_words"
    if 10 * a >= 9 * max(n, b) and 10 * ordered >= 9 * max(
        int(r["tokens"]), int(r["other_tokens"])
    ):
        return "near_copy"
    if 5 * a >= 4 * n:
        return "excerpt" if 5 * a < 4 * b else "edited"
    if 5 * combined >= 4 * n:
        return "combined"
    if 20 * a >= 3 * n and a >= 100:
        return "partial"
    if r["archive_year"]:
        return "before_2000"
    if 5 * int(r["same_day_shared"]) >= 4 * n:
        return "same_day"
    if 5 * int(r["later_shared"]) >= 4 * n:
        return "later_only"
    # Friday promises a Monday follow-up. The two interviews have
    # different questions and little shared dialogue (see cnn_repeats.md).
    if r["url"].endswith("/1005/31/lkl.01.html"):
        return "distinct_followup"
    return "unresolved"


def check(pages, parts, notices):
    expected = {r["url"]: r for r in notices}
    if len(expected) != len(notices) or Counter(
        r["url"] for r in pages
    ) != Counter(expected.keys()):
        raise ValueError("Repeated or missing notice")
    groups = defaultdict(list)
    for x in parts:
        if (
            x["url"] not in expected
            or not x["other_ref"]
            or not x["other_date"]
            or x["other_date"] >= expected[x["url"]]["date"]
        ):
            raise ValueError("Component is not earlier")
        groups[x["url"]].append(x)
    for r in pages:
        u = r["url"]
        if any(r[k] != v for k, v in expected[u].items()):
            raise ValueError("Source notice changed")
        if r["earlier_exact"] and (
            r["other_ref"] != r["earlier_exact"]
            or r["same_words"] != "1"
            or r["probe_hit"] != "1"
        ):
            raise ValueError("Exact match failed verification")
        if not (
            r["other_date"] and r["other_date"] < r["date"] and r["other_ref"]
        ):
            raise ValueError("Check chronology")
        if (
            not 0
            <= int(r["shared"])
            <= min(int(r["phrases"]), int(r["other_phrases"]))
        ):
            raise ValueError("Impossible overlap")
        if (
            not 0
            <= int(r["ordered"])
            <= min(int(r["tokens"]), int(r["other_tokens"]))
        ):
            raise ValueError("Impossible ordered count")
        origins = groups[u]
        if len(origins) != len({x["other_ref"] for x in origins}) or any(
            not 0 < int(x["added"]) <= int(x["shared"]) for x in origins
        ):
            raise ValueError("Invalid contribution")
        if sum(int(x["added"]) for x in origins) != int(r["combined"]) or int(
            r["combined"]
        ) > int(r["phrases"]):
            raise ValueError("Combined share does not reconcile")
        if r["decision"] != decision(r):
            raise ValueError(f"Review {u}")


COPIES = {"exact", "same_words", "near_copy"}


def metadata(page, row):
    if any(page[k] != row[k] for k in ("url", "text_sha256")):
        raise ValueError("Repeat evidence belongs to another transcript")
    return dict(
        repeat_decision=row["decision"],
        repeat_copy_of=(
            row["other_ref"] if row["decision"] in COPIES else None
        ),
        repeat_recording=row["caption_ref"] or None,
    )


def reviewed():
    pages = read("repeats_pages")
    check(pages, read("repeats_parts"), read("labels_encores"))
    return pages


def build():
    pages = reviewed()
    counts = Counter((r["code"], r["decision"]) for r in pages)
    categories = sorted({v for _, v in counts})
    out = []
    for code in sorted({k for k, _ in counts}):
        cells = {v: counts[code, v] for v in categories}
        out.append(
            dict(
                code=code,
                notices=sum(cells.values()),
                linked=sum(cells[k] for k in STRONG),
                **cells,
            )
        )
    return out


if __name__ == "__main__":
    rows = build()
    with (HERE / "cnn_repeats_summary.csv").open("w") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

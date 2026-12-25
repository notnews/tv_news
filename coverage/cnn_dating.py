"""Distinguish date suggestions, recording support and source versions."""

import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / f"cnn_dating_{name}.csv").open() as f:
        return list(csv.DictReader(f))


def index(rows):
    keyed = {p["url"]: p for p in rows}
    if len(keyed) != len(rows):
        raise ValueError("Repeated page")
    return keyed


def comparison(row):
    """Use the entire larger page to avoid treating excerpts as copies."""
    a, b = (int(row[k]) for k in ("phrases", "archive_phrases"))
    shared = int(row["shared"])
    if min(a, b) == 0:
        return "insufficient"
    if shared < 0.2 * min(a, b):
        return "different"
    if shared < 0.9 * max(a, b):
        return "partial"
    if row["captured"] < row["proposal"].replace("-", ""):
        return "text_predates_proposal"
    return "similar"


def supports(r):
    return r and int(r["shared"]) >= max(300, 0.2 * int(r["phrases"]))


def weak(r):
    return (
        r
        and int(r["caption_phrases"]) >= 2500
        and int(r["shared"]) <= min(100, 0.02 * int(r["phrases"]))
    )


def classify(a, b):
    if supports(a):
        return "both" if supports(b) else "listed_supported"
    if supports(b):
        return "recording" if weak(a) else "alternative_only"
    return "undetermined"


def decisions():
    notes = index(read("notes"))
    versions = index(read("versions"))
    recordings = defaultdict(list)
    for r in read("recordings") + read("lead"):
        recordings[r["url"], r["side"]].append(r)
    pages = read("pages")
    pages.extend(
        p
        for key in ("older", "paired")
        for p in read(key)
        if p["url"] in versions
    )
    index(pages)
    result = []
    for p in pages:
        u = p["url"]
        a, b = [
            max(
                recordings.get((u, key), ()),
                key=lambda x: int(x["shared"]),
                default=None,
            )
            for key in ("listed", "suggested")
        ]
        test = classify(a, b)
        review = notes.pop(u, None)
        version = versions.pop(u, None)
        basis = day = evidence = ""
        if p["reason"] == "validation":
            basis = "positive_control"
        elif test == "recording":
            if review and review["reviewed_date"] != p["proposal"]:
                raise ValueError(u)
            basis = "recording"
            day = p["proposal"]
            evidence = "https://archive.org/details/" + b["recording"]
        elif review and review["reviewed_date"]:
            if supports(a) or review["rid"] != p["rid"]:
                raise ValueError(u)
            basis = "context"
            day = review["reviewed_date"]
            evidence = review["evidence"]
        if version and (
            version["source_sha256"] != p["sha"]
            or version["date"] != p["date"]
        ):
            raise ValueError(u)
        result.append(
            dict(
                url=u,
                sha=p["sha"],
                code=p["code"],
                date=p["date"],
                proposal=p["proposal"],
                test=test,
                listed_shared=a["shared"] if a else "",
                suggested_shared=b["shared"] if b else "",
                basis=basis,
                reviewed_date=day,
                evidence=evidence,
                version=version["ref"] if version else "",
            )
        )
    if notes or versions:
        raise ValueError("Detached evidence")
    return result


def lookup():
    return index(
        [r for r in read("decisions") if r["reviewed_date"] or r["version"]]
    )


def metadata(page, r):
    if (
        page["url"] != r["url"]
        or page["text_sha256"] != r["sha"]
        or str(page["url_date"]) != r["date"]
    ):
        raise ValueError(r["url"])
    return dict(
        dating_date_proposed=r["reviewed_date"] or None,
        dating_basis=r["basis"] or None,
        dating_evidence=r["evidence"] or None,
        dating_version=r["version"] or None,
    )


if __name__ == "__main__":
    rows = decisions()
    with (HERE / "cnn_dating_decisions.csv").open("w") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

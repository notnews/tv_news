"""Summarize the Fox research panel without exporting records or text."""

import csv
import sys

from build import HERE, aggregate, save

GAPS = {
    "stems": {"stems_only"},
    "abstract": {"abstract_only"},
    "listing": {"listing_only"},
    "weak_identity": {"label_only", "one_cue", "host_only"},
    "unusable": {"empty", "short", "language", "repetitive"},
    "other_program": {"substitution", "different_label", "conflict"},
    "timing_or_review": {
        "open",
        "shifted",
        "provisional",
        "partial",
        "repeat_covered",
        "overnight_lead",
        "recording_only",
    },
    "unmatched": {"no_match"},
}


def recovery(row):
    """Count a date once, keeping weak cues and episode judgments separate."""
    result = row["result"]
    reading = result == "reading"
    caption = result in {"archive", "ucla"}
    outside = result == "other_airing"
    selected = reading or caption or outside
    original = row["inventory"] == "1"
    speaker = caption and row["caption_status"] == "speaker_supported"
    episode = row["document_judgment"] in {
        "clip_and_document",
        "dated_event",
        "repeat_covered",
    }
    gaps = {k: int(result in reasons) for k, reasons in GAPS.items()}
    if sum(gaps.values()) != int(not selected):
        raise ValueError(f"Unclassified or ambiguous result {result}")
    return dict(
        scheduled=1,
        inventory=int(original),
        extended_website=int(row["extended_website"]),
        reading=int(reading),
        archive_added=int(result == "archive"),
        ucla_added=int(result == "ucla"),
        other_airing_added=int(outside),
        supported=int(selected),
        gained=int(selected and not original),
        held_back=int(original and not selected),
        speaker_only=int(speaker),
        episode_added=int(episode and not selected),
        remaining=int(not selected),
        **gaps,
    )


def audit(rows):
    with (HERE / "fox_news.csv").open(encoding="utf-8") as f:
        releases = {(r["show"], int(r["year"])): r for r in csv.DictReader(f)}
    for r in rows:
        k = r["show"], r["year"]
        source = releases.pop(k)
        if r["scheduled"] != int(source["scheduled"]) or r["inventory"] != int(
            source["any_text"]
        ):
            raise ValueError(f"Release calendar mismatch for {k}")
        if sum(r[k] for k in GAPS) != r["remaining"]:
            raise ValueError(f"Gap counts disagree for {k}")
        if r["inventory"] + r["gained"] - r["held_back"] != r["supported"]:
            raise ValueError(f"Recovery totals disagree for {k}")
    if releases:
        raise ValueError("Missing program-years")


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8", newline="") as panel:
        rows = aggregate(csv.DictReader(panel), recovery)
    audit(rows)
    save("fox_recovery.csv", rows)

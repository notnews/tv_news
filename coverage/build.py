"""Count unique scheduled program-dates in two released calendars."""

import csv
import sys
from collections import Counter, defaultdict
from datetime import date
from io import TextIOWrapper
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def fox(row):
    site = int(row["n_transcripts"]) > 0
    archive = int(row["slot_with_text"] or 0) > 0
    ucla = int(row["ucla_slot_text"] or 0) > 0
    return dict(
        scheduled=1,
        website=int(site),
        archive_added=int(archive and not site),
        ucla_added=int(ucla and not (site or archive)),
        any_text=int(site or archive or ucla),
    )


def cnn(row):
    status = row["status"]
    if status not in {"represented", "notice", "absent", "empty"}:
        raise ValueError(status)
    original = status == "represented"
    added = bool(int(row["restored"]) or int(row["supplement"]))
    if added and status == "notice":
        raise ValueError("Revisit the exclusion of notice-only dates")
    return dict(
        scheduled=1,
        notice_only=int(status == "notice"),
        adjusted=int(status != "notice"),
        original=int(original),
        additional=int(added and not original),
        combined=int(original or added),
    )


def aggregate(rows, measure):
    seen = set()
    counts = defaultdict(Counter)
    for row in rows:
        show = row["show"]
        day = date.fromisoformat(row["date"])
        if not show or (show, day) in seen:
            raise ValueError(f"Missing or duplicate key: {show} {day}")
        seen.add((show, day))
        counts[show, day.year].update(measure(row))
    return [
        dict(show=show, year=year, **values)
        for (show, year), values in sorted(counts.items())
    ]


def save(name, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8", newline="") as f:
        fox_rows = aggregate(csv.DictReader(f), fox)
    with ZipFile(sys.argv[2]) as archive:
        with archive.open("coverage.csv") as f:
            reader = csv.DictReader(TextIOWrapper(f, encoding="utf-8"))
            cnn_rows = aggregate(reader, cnn)
    save("fox_news.csv", fox_rows)
    save("cnn.csv", cnn_rows)

"""Summarize V7 program evidence and preserve source fields."""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIRECT = {
    "archive",
    "marker",
    "opening",
    "recording",
    "same_tokens",
    "same_text",
}
BASES = DIRECT | {"review", "period"}


def read(name):
    with (HERE / f"cnn_labels_{name}.csv").open() as f:
        return list(csv.DictReader(f))


def index(rows):
    changes = {}
    for r in rows:
        if r["url"] in changes or r["basis"] not in BASES or not r["proposed"]:
            raise ValueError(f"Check label evidence for {r['url']}")
        changes[r["url"]] = r
    return changes


def summary():
    groups = defaultdict(Counter)
    for r in index(read("changes")).values():
        g = groups[r["code"], r["issue"], r["proposed"]]
        g[r["basis"]] += 1
    return [
        dict(
            code=c,
            issue=i,
            proposed=t,
            pages=sum(g.values()),
            **{k: g[k] for k in sorted(BASES)},
        )
        for (c, i, t), g in sorted(groups.items())
    ]


def resolve(page, r):
    if (
        page["url"] != r["url"]
        or page["text_sha256"] != r["text_sha256"]
        or (page["program"] or "") != r["original_program"]
        or (page["aired_time"] or "") != r["time"]
    ):
        raise ValueError(f"V7 identity mismatch for {page['url']}")
    return dict(
        program_supported=r["proposed"] if r["basis"] in DIRECT else None,
        program_candidate=r["proposed"],
        basis=r["basis"],
        issue=r["issue"],
        time_proposed=r["time_proposed"] or None,
    )


def attach(path, dest):
    import pyarrow as pa
    import pyarrow.parquet as pq

    import cnn_dating
    import cnn_repeats
    import cnn_unmarked

    if dest.exists():
        raise FileExistsError(dest)
    fields = [
        "url",
        "text_sha256",
        "program",
        "aired_time",
        "url_date",
        "code",
        "segment",
    ]
    t = pq.read_table(path, columns=fields)
    changes = index(read("changes"))
    repeats = {r["url"]: r for r in cnn_repeats.reviewed()}
    reuse = cnn_unmarked.lookup()
    dates = cnn_dating.lookup()
    seen = set()
    out = []
    for batch in t.to_batches():
        for page in batch.to_pylist():
            u = page["url"]
            if u in seen:
                raise ValueError(f"Repeated URL {u}")
            seen.add(u)
            r = changes.pop(u, None)
            info = resolve(page, r) if r else {}
            if u in repeats:
                info.update(cnn_repeats.metadata(page, repeats.pop(u)))
            if u in reuse:
                info.update(cnn_unmarked.metadata(page, reuse.pop(u)))
            if u in dates:
                info.update(cnn_dating.metadata(page, dates.pop(u)))
            out.append(info)
    if changes or repeats or reuse or dates or len(seen) != 327612:
        raise ValueError("Incomplete V7 input")
    for name in [
        "program_supported",
        "program_candidate",
        "basis",
        "issue",
        "time_proposed",
        "repeat_decision",
        "repeat_copy_of",
        "repeat_recording",
        "reuse_decision",
        "reuse_comparison_url",
        "reuse_conflict_url",
        "reuse_posting_peer",
        "reuse_recording",
        "reuse_recording_status",
        "reuse_time_proposed",
        "reuse_date_proposed",
        "dating_date_proposed",
        "dating_basis",
        "dating_evidence",
        "dating_version",
    ]:
        t = t.append_column(
            name, pa.array([r.get(name) for r in out], type=pa.string())
        )
    for name in ("duplicates", "similar", "encores"):
        urls = {r["url"] for r in read(name)}
        if not urls <= seen:
            raise ValueError(name)
        t = t.append_column(
            name, pa.array([u in urls for u in t["url"].to_pylist()])
        )
    pq.write_table(t, dest, compression="zstd")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--attach", nargs=2, type=Path, metavar=("V7", "OUTPUT")
    )
    args = parser.parse_args()
    if args.attach:
        attach(*args.attach)
    else:
        rows = summary()
        with (HERE / "cnn_labels_summary.csv").open("w") as f:
            w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            w.writeheader()
            w.writerows(rows)

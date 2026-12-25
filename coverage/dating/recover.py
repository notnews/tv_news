"""Keep earlier, substantively different versions under distinct keys."""

import gzip
import hashlib
import sys
from collections import Counter

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

from documents import collect, doc
from frame import cov, read, root, save
from prior import previous
from reference import samples, tokens
from screen import records

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402


def matches(idx, body):
    x = np.asarray(samples(tokens(body)), dtype=np.uint64) << 32
    lo = idx.searchsorted(x)
    hi = idx.searchsorted(x | np.uint64(0xFFFFFFFF), side="right")
    # Ignore ubiquitous phrases, then compare the actual words.
    counts = Counter(
        int(i)
        for a, b in zip(lo, hi)
        if b - a <= 250
        for i in (idx[a:b] & 0xFFFFFFFF)
    )
    return {i for i, n in counts.items() if n >= 2}


def main():
    idx = np.load(root / "index.npy", mmap_mode="r")
    refs = {
        r["url"]: r
        for key in (
            "initial",
            "headings",
            "cnn_dating_older",
            "cnn_dating_paired",
        )
        for r in read(root / (key + ".csv"))
    }
    byid = {}
    for r in read(root / "cnn_dating_history.csv"):
        if int(r["shared"]) >= 0.2 * min(
            int(r[k]) for k in ("phrases", "archive_phrases")
        ):
            continue
        p = refs[r["url"]]
        path = root / "history" / p["rid"]
        assert (
            hashlib.sha256(
                gzip.open(path.with_suffix(".gz")).read()
            ).hexdigest()
            == r["html_sha256"]
        )
        text = path.with_suffix(".txt").read_text()
        assert len(grams(text)) == int(r["archive_phrases"])
        byid[p["rid"]] = (r, p, text, matches(idx, text))
    needed = set().union(*(x[-1] for x in byid.values()))
    print("scanning", len(byid), len(needed), flush=True)
    dates = {r[0]["date"] for r in byid.values()}
    meta = {
        p["rid"]: p
        for p in records()
        if p["rid"] in needed or p["date"] in dates
    }
    needed.update(meta)
    collect(needed)
    result = []
    for r, p, text, hits in byid.values():
        a = grams(text)
        same = {i for i, p2 in meta.items() if p2["date"] == r["date"]}
        hits.update(same)
        overlap = set()
        for i in same:
            overlap.update(a & grams(doc(i)["text"]))
        n, peer = max(
            ((len(a & grams(doc(i)["text"])), meta[i]["ref"]) for i in hits),
            default=(0, ""),
        )
        m, other = max(
            (len(a & grams(z["text"])), z["ref"]) for z in previous()
        )
        item = dict(
            url=r["url"],
            source_sha256=p["sha"],
            show=p["code"],
            date=r["printed"],
            time=r["clock"],
            ref=r["ref"],
            html_sha256=r["html_sha256"],
            text_sha256=hashlib.sha256(text.encode()).hexdigest(),
            words=len(tokens(text)),
            phrases=len(a),
            shared_current=r["shared"],
            same_day_shared=len(overlap),
            compared=len(hits),
            closest_v7=peer,
            v7_shared=n,
            closest_prior=other,
            prior_shared=m,
            text=text,
        )
        result.append(item)
        print(p["rid"], item["time"], len(a), n, peer, m, flush=True)
    pq.write_table(
        pa.Table.from_pylist(result),
        root / "cnn_dating_versions.parquet",
        compression="zstd",
    )
    save(
        "cnn_dating_versions",
        [{k: v for k, v in r.items() if k != "text"} for r in result],
    )


if __name__ == "__main__":
    main()

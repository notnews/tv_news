"""Check pairs against words and preserve subtitle cues for local review."""

import gzip
import hashlib
import json
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

from frame import root
from rapidfuzz.distance import LCSseq
from reference import rows, tokens

folder = root / "docs"
folder.mkdir(exist_ok=True)


def fetch(task):
    group, wanted = task
    for j, row in rows(group):
        rid = (group << 16) | j
        if rid not in wanted:
            continue
        path = folder / f"{rid}.gz"
        if path.exists():
            continue
        assert (
            hashlib.sha256(row["text"].encode()).hexdigest()
            == row["text_sha256"]
        )
        temp = path.with_suffix(".part")
        with gzip.open(temp, "wt", compresslevel=1) as f:
            json.dump(dict(text=row["text"], subhead=row["subhead"] or ""), f)
        temp.replace(path)


def doc(i):
    with gzip.open(folder / f"{i}.gz", "rt") as f:
        return json.load(f)


@lru_cache(maxsize=10)
def words(i):
    w = tokens(doc(i)["text"])
    return w, set(zip(w, w[1:], w[2:], w[3:], w[4:]))


def measure(item):
    i, j, k = item
    a, x = words(i)
    b, y = words(j)
    n = len(x & y)
    ordered = LCSseq.similarity(a, b) if n >= 0.70 * max(len(x), len(y)) else 0
    return dict(i=i, j=j, probes=k, n=n, x=len(x), y=len(y), ordered=ordered)


def main():
    items = json.loads((root / "candidates.json").read_text())
    groups = defaultdict(set)
    for i, j, k in items:
        for rid in (i, j):
            if not (folder / f"{rid}.gz").exists():
                groups[rid >> 16].add(rid)
    with ProcessPoolExecutor(4) as pool:
        for j, _ in enumerate(pool.map(fetch, sorted(groups.items())), 1):
            if j % 80 == 0:
                print("read", j, flush=True)
        with (root / "scores.tmp").open("w") as f:
            for j, p in enumerate(pool.map(measure, items, chunksize=10), 1):
                f.write(json.dumps(p) + "\n")
                if j % 3000 == 0:
                    print("scored", j, flush=True)
    (root / "scores.tmp").replace(root / "scores.jsonl")


if __name__ == "__main__":
    main()

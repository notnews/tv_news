"""Nominate candidate pairs across the whole V7 corpus."""

import json
from collections import defaultdict
from itertools import combinations

import numpy as np
from frame import cov, read, root


def ids():
    for f in sorted((root / "ref").glob("*.jsonl")):
        with f.open() as stream:
            yield from map(json.loads, stream)


def screen():
    index = np.load(root / "index.npy", mmap_mode="r")
    key = index >> 32
    bounds = np.flatnonzero(np.r_[True, key[:-1] != key[1:], True])
    n = np.diff(bounds)
    pairs = []
    # Each entry contains one of the 48 hashes and a row number.
    for size in range(2, 41):
        starts = bounds[:-1][n == size]
        if not len(starts):
            continue
        data = index[starts[:, None] + np.arange(size)] & np.uint64(0xFFFFFFFF)
        i, j = np.triu_indices(size, 1)
        pairs.append(((data[:, i] << 32) | data[:, j]).ravel())
    values, counts = np.unique(np.concatenate(pairs), return_counts=True)
    return {
        (int(k) >> 32, int(k) & 0xFFFFFFFF): int(n)
        for k, n in zip(values[counts >= 16], counts[counts >= 16])
    }


def main():
    pairs = screen()
    meta = {r["rid"]: r for r in ids()}
    lookup = {r["ref"]: k for k, r in meta.items()}
    assert len(meta) == len(lookup) == 327612
    known = read(cov / "cnn_repeats_pages.csv")
    control = [
        tuple(sorted([lookup[r["url"]], lookup[r["other_ref"]]]))
        for r in known
        if r["decision"] in {"exact", "same_words", "near_copy"}
        and r["source"] == "v7"
    ]
    print(
        "sketch",
        len(pairs),
        sum(k in pairs for k in control),
        len(control),
        flush=True,
    )
    exact = defaultdict(list)
    for k, r in meta.items():
        exact[r["hash"]].append(k)
    for group in exact.values():
        for pair in combinations(sorted(group), 2):
            pairs.setdefault(pair, 0)
    out = [(i, j, count) for (i, j), count in sorted(pairs.items())]
    refs = sorted({i for i, j, n in out} | {j for i, j, n in out})
    print(
        "with token matches",
        len(pairs),
        len(refs),
        sum(k in pairs for k in control),
        flush=True,
    )
    (root / "candidates.json").write_text(json.dumps(out))
    (root / "meta.json").write_text(json.dumps({i: meta[i] for i in refs}))


if __name__ == "__main__":
    main()

"""Find days supported by several other programs, ignoring the page's code."""

import json

import numpy as np
from scipy.sparse import csr_matrix

from frame import root


def records():
    for f in sorted((root / "ref").glob("*.jsonl")):
        with f.open() as stream:
            yield from map(json.loads, stream)


def matrix(rids):
    # Only store probes that could contribute a cross-page match.
    x = np.load(root / "index.npy", mmap_mode="r")
    starts = np.searchsorted(x, np.arange(64, dtype=np.uint64) << 58)
    ids = np.empty(max(rids) + 1, dtype=np.int32)
    ids[rids] = np.arange(len(rids), dtype=np.int32)
    cols = []
    sizes = []
    for block in np.split(x, starts[1:]):
        key = block >> 32
        edges = np.flatnonzero(np.r_[True, key[:-1] != key[1:], True])
        n = np.diff(edges)
        keep = (n >= 2) & (n <= 20)
        sizes.append(n[keep].astype(np.int32))
        cols.append(
            ids[(block[np.repeat(keep, n)] & 0xFFFFFFFF).astype(np.int32)]
        )
    count = np.concatenate(sizes)
    col = np.concatenate(cols)
    ptr = np.r_[0, count.cumsum(dtype=np.int32)].astype(np.int32)
    print("probes", len(count), "postings", len(col), flush=True)
    return csr_matrix(
        (np.ones(len(col), dtype=np.int32), col, ptr),
        shape=(len(count), len(rids)),
    )


def votes(hits, idx, codes, days):
    # One show contributes up to six votes on a date, even if its
    # transcript was split across segments or copied to several URLs.
    perpage = hits.data
    j = hits.indices
    i = np.repeat(np.arange(hits.shape[0]), np.diff(hits.indptr))
    other = codes[j]
    keep = (perpage >= 2) & (other != codes[i + idx]) & (other != 0)
    i, j, other = i[keep], j[keep], other[keep]
    key = (i * 10000 + days[j]) * 256 + other
    order = np.argsort(key)
    key = key[order]
    cuts = np.flatnonzero(np.r_[True, key[:-1] != key[1:]])
    if not len(key):
        return {}
    best = np.minimum(6, np.maximum.reduceat(perpage[keep][order], cuts))
    groups = key[cuts] // 256
    breaks = np.flatnonzero(np.r_[True, groups[:-1] != groups[1:]])
    score = np.add.reduceat(best, breaks)
    shows = np.diff(np.r_[breaks, len(groups)])
    result = {}
    for v, n, k in zip(groups[breaks], score, shows):
        row, d = divmod(int(v), 10000)
        if k >= 2 or d == days[idx + row]:
            result.setdefault(row, []).append((int(n), int(k), d))
    return result


def main():
    raw = [(r["rid"], r["date"], r["show"].lower()) for r in records()]
    assert len(raw) == 327612
    dates, days = np.unique([r[1] for r in raw], return_inverse=True)
    code, codes = np.unique([r[2] for r in raw], return_inverse=True)
    assert len(dates) < 10000 and len(code) < 256 and code[0] == ""
    refs = matrix([r[0] for r in raw])
    targets = refs.T.tocsr()
    with (root / "scores.tmp").open("w") as f:
        f.write(
            "rid,score,shows,date,first,n_first,"
            "day_first,second,n_second,day_second\n"
        )
        for start in range(0, len(raw), 4096):
            stop = min(start + 4096, len(raw))
            byrow = votes(targets[start:stop] @ refs, start, codes, days)
            for i in range(start, stop):
                options = sorted(byrow.get(i - start, ()), reverse=True)
                own = (
                    next(
                        (n, k, dates[d]) for n, k, d in options if d == days[i]
                    )
                    if any(d == days[i] for n, k, d in options)
                    else (0, 0, raw[i][1])
                )
                others = [
                    (n, k, dates[d]) for n, k, d in options if d != days[i]
                ]
                top, second = (others + [(0, 0, "")] * 2)[:2]
                f.write(
                    ",".join(map(str, (raw[i][0], *own, *top, *second))) + "\n"
                )
            if start % 40960 == 0:
                print(start, flush=True)
    (root / "scores.tmp").replace(root / "scores.csv")


if __name__ == "__main__":
    main()

"""Build a compact cross-date phrase index of corrected CNN website pages."""

import hashlib
import json
import re
import shutil
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pyarrow.parquet as pq
from frame import data, private, root

cache = root / "ref"
cache.mkdir(exist_ok=True)
fp = pq.ParquetFile(data / "cnn-transcripts.parquet")
patch = {
    (r["source"], r["source_row"]): r
    for r in pq.read_table(private / "cnn-v7/cnn_patch.parquet").to_pylist()
}
pattern = re.compile("[a-z0-9]+")


def tokens(text):
    return pattern.findall(text.lower())


def digest(words):
    return hashlib.sha256(" ".join(words).encode()).hexdigest()


def samples(words):
    # One bottom-k sketch per page avoids a matrix of permutations over
    # 1.5 billion words. We recheck every candidate on the original words.
    n = len(words) - 4
    if n <= 0:
        return []
    codes = np.fromiter(
        map(zlib.crc32, " ".join(words).encode().split()),
        dtype=np.uint32,
        count=len(words),
    )
    h = codes[:n].copy()
    for i in range(1, 5):
        h *= np.uint32(16777619)
        h ^= codes[slice(i, i + n)]
    h ^= h >> 16
    h *= np.uint32(2246822519)
    h ^= h >> 13
    h *= np.uint32(3266489917)
    h ^= h >> 16
    # Deduplicate after partitioning, then retry on heavily repeated text.
    k = min(n, 96)
    small = np.unique(np.partition(h, k - 1)[:k])
    if len(small) < 48:
        small = np.unique(h)
    return small[:48].tolist()


def rows(group):
    batch = fp.read_row_group(
        group,
        columns=[
            "source",
            "source_row",
            "text_sha256",
            "url",
            "url_date",
            "code",
            "segment",
            "subhead",
            "aired_time",
            "aired_date",
            "same_text_as_url",
            "text",
        ],
    )
    for i, r in enumerate(batch.to_pylist()):
        fix = patch.get((r["source"], r["source_row"]))
        r["original_sha"] = r["text_sha256"]
        if fix:
            assert r["text_sha256"] == fix["old_sha256"]
            r.update(text=fix["text"], text_sha256=fix["text_sha256"])
        yield i, r


def collect(group):
    slot = cache / f"{group:03}.npy"
    meta = cache / f"{group:03}.jsonl"
    if slot.exists() and meta.exists():
        return
    if shutil.disk_usage(root).free < 2_000_000_000:
        raise OSError("Space")
    records = []
    values = []
    for idx, r in rows(group):
        words = tokens(r["text"])
        probes = samples(words)
        assert idx < 65536
        rid = (group << 16) | idx
        values.extend((h << 32) | rid for h in probes)
        records.append(
            dict(
                rid=rid,
                date=str(r["url_date"]),
                show=r["code"] or "",
                day=str(r["aired_date"] or ""),
                time=r["aired_time"] or "",
                sha=r["original_sha"],
                body_sha=r["text_sha256"],
                old=r["same_text_as_url"] or "",
                segment=r["segment"],
                ref=r["url"],
                hash=digest(words),
                probes=len(probes),
                words=len(words),
            )
        )
    tmp = meta.with_suffix(".part")
    tmp.write_text("".join(json.dumps(x) + "\n" for x in records))
    tmp.replace(meta)
    with tmp.open("wb") as handle:
        np.save(handle, np.array(values, dtype=np.uint64))
    tmp.replace(slot)


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        for i, _ in enumerate(pool.map(collect, range(fp.num_row_groups)), 1):
            if i % 40 == 0:
                print(i, flush=True)
    index = np.concatenate(
        [np.load(cache / f"{i:03}.npy") for i in range(fp.num_row_groups)]
    )
    index.sort()
    np.save(root / "index.npy", index)
    print(len(index), len(patch), flush=True)

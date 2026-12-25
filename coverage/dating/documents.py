"""Check pairs against words and preserve subtitle cues for local review."""

import gzip
import hashlib
import json
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

from frame import root
from reference import rows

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


def collect(keys):
    todo = defaultdict(set)
    for rid in keys:
        if not (folder / f"{rid}.gz").exists():
            todo[rid >> 16].add(rid)
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(fetch, sorted(todo.items())))


if __name__ == "__main__":
    import sys

    from frame import read

    collect(
        {
            int(r["rid"])
            for name in sys.argv[1:]
            for r in read(root / (name + ".csv"))
        }
    )

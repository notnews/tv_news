"""Fetch public Archive details for the selected hours, caching responses."""

import hashlib
import json
import shutil
import time
from concurrent.futures import ThreadPoolExecutor

import requests
from archive_news_cc.fetch import (
    fetch_details_html,
    make_session,
    write_atomic,
)

from frame import private, read, root

folder = root / "captures"
folder.mkdir(exist_ok=True)
sessions = make_session(timeout=25, retries=1)


def search(batch, channel="CNNW_"):
    name = ("" if channel == "CNNW_" else channel) + hashlib.sha256(
        " ".join(batch).encode()
    ).hexdigest()[:16]
    path = folder / (name + ".json")
    if not path.exists():
        query = " OR ".join("identifier:" + channel + x + "*" for x in batch)
        res = sessions.get(
            "https://archive.org/advancedsearch.php",
            params={
                "q": query,
                "output": "json",
                "rows": 100,
                "fl[]": "identifier",
            },
        )
        res.raise_for_status()
        assert res.json()["response"]["numFound"] < 100
        write_atomic(path, res.content, False)
    return [
        r["identifier"]
        for r in json.loads(path.read_text())["response"]["docs"]
    ]


def fetch(i):
    p = folder / (i + ".html.gz")
    if p.exists():
        return
    saved = private / "cnn-unmarked/captures" / p.name
    if saved.exists():
        shutil.copyfile(saved, p)
        return
    if shutil.disk_usage(root).free < 2_000_000_000:
        raise OSError("Space")
    time.sleep(0.4)
    try:
        body = fetch_details_html(sessions, i)
        if i.encode() in body:
            write_atomic(p, body, True)
    except requests.RequestException as exc:
        print(i, type(exc).__name__, flush=True)


def main():
    import sys

    name = sys.argv[1]
    hours = {
        r[k]
        for r in read(root / (name + ".csv"))
        for k in ("listed", "suggested")
        if r[k] >= "20090701"
    }
    refs = set()
    for feed in ("CNNW_", "CNN_"):
        missing = sorted(hours - {i.split("_", 1)[1][:13] for i in refs})
        if feed == "CNN_":
            missing = [h for h in missing if h < "20120601"]
        for n in range(0, len(missing), 18):
            batch = missing[slice(n, n + 18)]
            refs.update(
                i
                for i in search(batch, feed)
                if i.split("_", 1)[1][:13] in batch
            )
    (root / (name + "_ids.json")).write_text(json.dumps(sorted(refs)))
    print("hours", len(hours), "recordings", len(refs), flush=True)
    with ThreadPoolExecutor(3) as pool:
        for j, _ in enumerate(pool.map(fetch, sorted(refs)), 1):
            if j % 40 == 0:
                print(j, flush=True)


if __name__ == "__main__":
    main()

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
    saved = private / "cnn-labels/recordings" / p.name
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
    hours = {r["hour"] for r in read(root / "requests.csv")}
    hours -= {
        r["hour"]
        for src in ("sample", "year")
        for r in read(root / f"{src}.csv")
    }
    listing = json.loads((private / "ia_cnnw_listing.json").read_text())
    refs = {r["identifier"] for r in listing if r["identifier"][5:18] in hours}
    prior = sorted(hours - {v[5:18] for v in refs})
    with ThreadPoolExecutor(3) as pool:
        jobs = [pool.submit(fetch, i) for i in sorted(refs, reverse=True)]
        print(len(hours), len(refs), len(prior), flush=True)
        for j in range(0, len(prior), 18):
            batch = prior[slice(j, j + 18)]
            try:
                for i in search(batch):
                    if i[5:18] in batch and i not in refs:
                        jobs.append(pool.submit(fetch, i))
                        refs.add(i)
            except requests.RequestException as exc:
                print("search", j, type(exc).__name__, flush=True)
        (root / "selected.json").write_text(json.dumps(sorted(refs)))
        for j, f in enumerate(jobs, 1):
            f.result()
            if j % 80 == 0:
                print(j, len(jobs), flush=True)


if __name__ == "__main__":
    main()

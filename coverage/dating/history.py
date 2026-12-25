"""Check earliest captures of CNN pages with proposed later dates."""

import gzip
import hashlib
import json
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import requests
from cnn_transcripts.parsers import parse_transcript

from frame import cov, private, read, root, save

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402

folder = root / "history"
folder.mkdir(exist_ok=True)


def fetch(item):
    p, stamp, url = item
    path = folder / (p["rid"] + ".gz")
    ref = f"https://web.archive.org/web/{stamp}id_/{url}"
    if not path.exists():
        try:
            resp = requests.get(ref, timeout=35, allow_redirects=False)
        except requests.RequestException as exc:
            print(p["rid"], type(exc).__name__, flush=True)
            return
        if resp.status_code in (429, 403):
            raise RuntimeError(resp.status_code)
        if resp.status_code != 200:
            print(p["rid"], resp.status_code, flush=True)
            return
        path.write_bytes(gzip.compress(resp.content))
    raw = gzip.open(path).read()
    try:
        html = raw.decode()
    except UnicodeDecodeError:
        html = raw.decode("windows-1252", errors="replace")
    try:
        page = parse_transcript(
            html,
            url,
            datetime.fromtimestamp(path.stat().st_mtime, timezone.utc),
        )
    except (ValueError, AttributeError, IndexError):
        return
    if not page.text:
        return
    old = json.load(gzip.open(root / "docs" / (p["rid"] + ".gz"), "rt"))
    a, b = grams(old["text"]), grams(page.text)
    path.with_suffix(".txt").write_text(page.text)
    return dict(
        url=p["url"],
        ref=ref.replace("id_/", "/"),
        html_sha256=hashlib.sha256(raw).hexdigest(),
        date=p["date"],
        printed=str(page.aired_date),
        clock=str(page.aired_time),
        captured=stamp[:8],
        proposal=p["proposal"],
        phrases=len(a),
        archive_phrases=len(b),
        shared=len(a & b),
    )


def main():
    bykey = defaultdict(list)
    for f in sorted(
        (private / "cnn-wayback/cdx").glob("transcripts_0?.json.gz")
    ):
        for stamp, url in json.load(gzip.open(f))[1:]:
            bykey[url.lower().split("/transcripts/")[-1]].append((stamp, url))
    jobs = []
    for p in (
        read(root / "initial.csv")
        + read(root / "headings.csv")
        + read(root / "cnn_dating_older.csv")
    ):
        if p["date"] >= "2010" or p["proposal"] <= p["date"]:
            continue
        matches = bykey.get(p["url"].lower().split("/transcripts/")[-1])
        if matches:
            jobs.append((p, *min(matches)))
    print("attempts", len(jobs), flush=True)
    futures = []
    with ThreadPoolExecutor(2) as pool:
        for item in jobs:
            if not (folder / (item[0]["rid"] + ".gz")).exists():
                time.sleep(0.75)
            futures.append(pool.submit(fetch, item))
        out = []
        results = []
        for (p, stamp, url), f in zip(jobs, futures, strict=True):
            v = f.result()
            if v:
                out.append(v)
            results.append(
                dict(
                    url=p["url"],
                    stamp=stamp,
                    original=url,
                    parsed=int(bool(v)),
                )
            )
    save("cnn_dating_attempts", results)
    print(len(out))
    save("cnn_dating_history", out)


if __name__ == "__main__":
    main()

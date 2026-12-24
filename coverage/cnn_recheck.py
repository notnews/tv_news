"""Recheck unusually short dates and four still-empty V7 pages."""

import csv
import gzip
import hashlib
import json
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pyarrow.parquet as pq
import requests
from cnn_transcripts.parsers import ParseError, parse_transcript

base = Path(sys.argv[2])
z = Path(sys.argv[1])
with (z / "cnn-dates.csv").open() as f:
    dates = {(r["date"], r["show"]): r for r in csv.DictReader(f)}
groups = defaultdict(list)
names = {"cton": "cnnt", "ctn": "cnnt", "tlwjt": "cg"}
for b in pq.ParquetFile(z / "cnn-transcripts.parquet").iter_batches(
    columns=["url_date", "code", "wordcount", "segment", "text_sha256"]
):
    for r in b.to_pylist():
        k = str(r["url_date"]), names.get(r["code"], r["code"])
        if k in dates:
            groups[k].append(r)
jobs = []
for k, rows in groups.items():
    if sum(i["wordcount"] for i in rows) < 3000:
        for r in rows:
            jobs.append((*k, r["code"], r["segment"], r["wordcount"]))
for k, r in dates.items():
    if r["status"] == "empty" and not int(r["with_text"]):
        jobs.append((*k, k[1], "01", 0))
assert len({j[:2] for j in jobs}) == 31
raw = base / "raw"
raw.mkdir(parents=True, exist_ok=True)
print(len(jobs), flush=True)
with requests.Session() as s:
    for d, show, code, segment, old in jobs:
        path = raw / f"{d}_{code}_{segment}.json"
        if path.exists():
            continue
        url = f"https://transcripts.cnn.com/show/{code}/date/{d}"
        url += f"/segment/{segment}"
        try:
            time.sleep(1)
            res = s.get(url, timeout=20)
        except requests.RequestException:
            print("retry", url, flush=True)
            continue
        if res.status_code in {429, 403}:
            print(res.status_code, flush=True)
            break
        record = dict(
            date=d,
            show=show,
            url=url,
            original=old,
            status=res.status_code,
            final=res.url,
            fetched=datetime.now(timezone.utc).isoformat(),
            html_sha256=hashlib.sha256(res.content).hexdigest(),
        )
        if res.ok and res.url.rstrip("/") == url:
            path.with_suffix(".html.gz").write_bytes(
                gzip.compress(res.content)
            )
            try:
                page = parse_transcript(res.text, url)
                record.update(
                    aired=str(page.aired_date),
                    title=page.program,
                    current=page.wordcount,
                    text=page.text,
                )
            except ParseError:
                record.update(error="parse")
        if res.status_code < 500:
            path.write_text(json.dumps(record))
        print(d, show, old, res.status_code, record.get("current"), flush=True)

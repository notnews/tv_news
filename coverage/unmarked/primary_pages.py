"""Collect the named 8 p.m. page and the simultaneous primary special."""

import json
from datetime import date

import pyarrow.parquet as pq
from frame import data, root

p = root / "primary"
p.mkdir(exist_ok=True)
pages = pq.read_table(
    data / "cnn-transcripts.parquet",
    columns=["url", "text_sha256", "text"],
    filters=[
        ("url_date", "=", date(2016, 2, 9)),
        ("code", "in", ["se", "acd"]),
        ("aired_time", "=", "20:00"),
    ],
).to_pylist()
assert len(pages) == 2
for j, r in enumerate(pages):
    (p / f"{j}.json").write_text(json.dumps(r))

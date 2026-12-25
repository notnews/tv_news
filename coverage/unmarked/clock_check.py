"""Compare the Parts Unknown page with its advertised evening slot."""

import gzip
import hashlib
import json
import sys

from archive_news_cc.parse import parse_captions
from frame import cov, read, root, save
from retrieve import fetch, folder, search

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402

u = "http://transcripts.cnn.com/show/abpu/date/2015-09-27/segment/01"
p = next(
    r
    for r in read(root / "requests.csv")
    if r["hour"] == "20150927_1200"
    and r["rid"] in {v["rid"] for v in read(root / "sample.csv")}
)

assert json.loads((root / "meta.json").read_text())[p["rid"]]["ref"] == u
doc = json.load(gzip.open(root / "docs" / (p["rid"] + ".gz"), "rt"))
assert "Aired 8-9p ET" in doc["subhead"]
a = grams(doc["text"])
rows = []
for i in search(["20150928_0000"]):
    if not i.startswith("CNNW_20150928_0000"):
        continue
    fetch(i)
    raw = gzip.open(folder / (i + ".html.gz")).read()
    c = grams(parse_captions(raw))
    rows.append(
        dict(
            url=u,
            printed="08:00",
            advertised="20:00",
            recording=i,
            html_sha256=hashlib.sha256(raw).hexdigest(),
            phrases=len(a),
            caption_phrases=len(c),
            shared=len(a & c),
        )
    )
print(rows)
if rows:
    save("cnn_unmarked_clock", rows)

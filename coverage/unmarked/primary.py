"""Check AC360 between two New Hampshire primary conflicts."""

import gzip
import hashlib
import json
import sys

from archive_news_cc.parse import parse_captions
from frame import cov, root, save
from retrieve import fetch, folder, search

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402

rows = []
for rec in search(["20160210_0100", "20170210_0100"]):
    if not rec.startswith(("CNNW_20160210_0100", "CNNW_20170210_0100")):
        continue
    fetch(rec)
    raw = gzip.open(folder / (rec + ".html.gz")).read()
    c = grams(parse_captions(raw))
    for p in sorted((root / "primary").glob("*.json")):
        r = json.loads(p.read_text())
        a = grams(r["text"])
        rows.append(
            dict(
                url=r["url"],
                text_sha256=r["text_sha256"],
                recording=rec,
                html_sha256=hashlib.sha256(raw).hexdigest(),
                phrases=len(a),
                caption_phrases=len(c),
                shared=len(a & c),
            )
        )
        print(r["url"], rec, len(a & c), flush=True)
save(
    "cnn_unmarked_primary",
    sorted(rows, key=lambda r: (r["url"], r["recording"])),
)

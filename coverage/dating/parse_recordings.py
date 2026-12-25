"""Verify cached public recording HTML and save captions separately."""

import gzip
import hashlib
import json

from archive_news_cc.parse import parse_captions

from frame import root

dest = root / "captions"
dest.mkdir(exist_ok=True)
for f in sorted((root / "captures").glob("*.html.gz")):
    key = f.name.removesuffix(".html.gz")
    p = dest / (key + ".json")
    if p.exists():
        continue
    raw = gzip.open(f).read()
    assert key.encode() in raw
    text = parse_captions(raw)
    p.write_text(
        json.dumps(
            dict(
                identifier=key,
                text=text,
                html_sha256=hashlib.sha256(raw).hexdigest(),
            )
        )
    )
print(len(list(dest.glob("*.json"))))

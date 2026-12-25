"""Check programs that began before the listed hour."""

import gzip
import hashlib
import json
import sys
from datetime import datetime, timedelta

from archive_news_cc.parse import parse_captions

from frame import cov, read, root, save
from retrieve import fetch, folder, search

sys.path.insert(0, str(cov.resolve()))

from cnn_dialogue import grams  # noqa: E402


def main():
    q = read(root / "initial.csv") + read(root / "headings.csv")
    seen = {
        (p["url"], p["side"]) for p in read(root / "cnn_dating_recordings.csv")
    }
    jobs = []
    for p in q:
        for side in ("listed", "suggested"):
            if (p["url"], side) in seen or p[side] < "20090701":
                continue
            start = datetime.strptime(p[side], "%Y%m%d_%H%M")
            for n in [1, 2]:
                key = (start - timedelta(hours=n)).strftime("%Y%m%d_%H")
                jobs.append((key, p, side, n))
    hours = sorted({j[0] for j in jobs})
    ids = set()
    for i in range(0, len(hours), 16):
        ids.update(search(hours[slice(i, i + 16)]))
    print(len(ids), flush=True)
    out = []
    for i in sorted(ids):
        fetch(i)
        file = folder / (i + ".html.gz")
        if not file.exists():
            continue
        raw = gzip.open(file).read()
        cap = grams(parse_captions(raw))
        for key, p, side, n in jobs:
            if not i.startswith("CNNW_" + key):
                continue
            body = grams(
                json.load(gzip.open(root / "docs" / (p["rid"] + ".gz")))[
                    "text"
                ]
            )
            out.append(
                dict(
                    url=p["url"],
                    side=side,
                    hours_before=n,
                    recording=i,
                    html_sha256=hashlib.sha256(raw).hexdigest(),
                    phrases=len(body),
                    caption_phrases=len(cap),
                    shared=len(body & cap),
                )
            )
            if len(body & cap) > 300:
                print(p["rid"], side, i, len(body & cap), flush=True)
    save("cnn_dating_lead", out)


if __name__ == "__main__":
    main()

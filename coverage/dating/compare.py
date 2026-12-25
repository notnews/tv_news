"""Recheck complete phrases, candidate dates, peers and recording controls."""

import json
import sys
from collections import defaultdict

from documents import doc
from frame import cov, read, root, save
from prior import previous
from reference import rows
from screen import records

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402


def shared_dated(q):
    needed = defaultdict(set)
    days = {r[k] for r in q for k in ("date", "proposal")}
    for p in records():
        if p["date"] in days:
            needed[p["rid"] >> 16].add(p["rid"] % 65536)
    texts = defaultdict(list)
    for g, indices in sorted(needed.items()):
        for j, r in rows(g):
            if j in indices:
                texts[str(r["url_date"])].append(
                    (r["url"], r["code"] or "", r["text"])
                )
    for p in previous():
        if p["date"] in days:
            texts[p["date"]].append((p["ref"], p["show"] or "", p["text"]))
    return texts


def peer_score(a, r, candidates):
    x = []
    for ref, code, text in candidates:
        if ref == r["url"]:
            continue
        y = grams(text)
        x.append((len(y & a), ref, code, len(y)))
    n, url, _, size = max(x, default=(0, "", "", 0))
    others = sorted(
        [p for p in x if p[2].lower() != r["code"].lower() and p[2]],
        reverse=True,
    )
    best = others[0] if others else (0, "", "", 0)
    return dict(
        pages=len(x),
        peer=url if n else "",
        overlap=n,
        peer_size=size,
        other=best[1] if best[0] else "",
        other_shared=best[0],
    )


def main():
    q = read(root / "initial.csv") + read(root / "headings.csv")
    captures = defaultdict(list)
    for p in sorted((root / "captions").glob("*.json")):
        rec = p.stem
        captures[rec.split("_", 1)[1][:13]].append(p)
    out = []
    for r in q:
        a = grams(doc(r["rid"])["text"])
        for key in ("listed", "suggested"):
            for p in captures[r[key]]:
                b = json.loads(p.read_text())
                cap = grams(b["text"])
                out.append(
                    dict(
                        url=r["url"],
                        side=key,
                        recording=b["identifier"],
                        html_sha256=b["html_sha256"],
                        phrases=len(a),
                        caption_phrases=len(cap),
                        shared=len(a & cap),
                    )
                )
    save("cnn_dating_recordings", out)
    if not (root / "cnn_dating_peers.csv").exists():
        docs = shared_dated(q)
        peers = []
        for r in q:
            a = grams(doc(r["rid"])["text"])
            for day in (r["date"], r["proposal"]):
                peers.append(
                    dict(
                        url=r["url"],
                        date=day,
                        phrases=len(a),
                        **peer_score(a, r, docs[day])
                    )
                )
        save("cnn_dating_peers", peers)


if __name__ == "__main__":
    main()

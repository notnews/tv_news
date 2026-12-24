"""Score restricted CNN dialogue. Keep returned text fields private.

pages(day) returns CNN page dictionaries for an ISO date. panel maps
(date, show) pairs to first-review records. Use strong on CSV score rows.
"""

import hashlib
import re
from datetime import date, timedelta


def grams(text):
    w = re.findall("[a-z0-9]+", text.lower())
    return set(zip(w, w[1:], w[2:], w[3:], w[4:]))


def strong(r):
    cutoff = max(100, 0.2 * int(r["phrases"]))
    return (
        r["control"] not in ("", None)
        and int(r["shared"]) >= cutoff > int(r["second"])
        and int(r["shared"]) > 5 * int(r["control"])
    )


def recording_scores(d, items, pages):
    """Score (source, day, show, hour, reference, text) rows privately."""
    same = pages(d)
    candidates = [grams(p["text"]) for p in same]
    prior = [
        grams(p["text"])
        for p in pages(str(date.fromisoformat(d) - timedelta(days=7)))
    ]
    rows = []
    for source, day, show, hour, ref, body in items:
        seq = grams(body)

        def hit(p):
            return len(seq & p)

        scores = sorted(
            ((hit(p), i) for i, p in enumerate(candidates)), reverse=True
        )
        best, i = scores[0] if scores else (0, 0)
        second = scores[1][0] if len(scores) > 1 else 0
        other = max(map(hit, prior)) if prior else None
        page = same[i] if best > second else {}
        row = dict(
            source=source,
            date=day,
            show=show,
            hour=hour,
            ref=ref,
            words=len(body.split()),
            phrases=len(seq),
            pages=len(same),
            shared=best,
            second=second,
            control=other if other is not None else "",
            code=page.get("code", ""),
            segment=page.get("segment", ""),
            time_et=page.get("aired_time", ""),
            page=page.get("url", ""),
            sha256=hashlib.sha256(body.encode()).hexdigest(),
            intro=body[:230],
            subhead=page.get("subhead", ""),
        )
        rows.append(row)
    return rows


def excerpt_score(r, control, pages, panel):
    """Compare one excerpt and its control with the same winning page."""
    d = r["date"]
    primary = grams(r["text"])
    other = grams(control["text"]) if control else set()
    hits = []
    for a in pages(d):
        p = grams(a["text"])
        hits.append(
            (
                len(p & primary),
                len(p & other),
                a["url"],
                a["code"],
                a["segment"],
                a["aired_time"],
            )
        )
    hits.sort(reverse=True)
    top, ctl, url, code, seg, hour = (
        hits[0] if hits else (0, 0, "", "", "", "")
    )
    rival = hits[1][0] if len(hits) > 1 else 0
    threshold = max(80, len(primary) * 0.15)
    strong = bool(
        control and top >= threshold and top >= 5 * ctl and rival < threshold
    )
    return dict(
        date=d,
        words=r["words"],
        segments=r["retained"],
        ellipsis=r["truncated"],
        phrases=len(primary),
        pages=len(hits),
        shared=top,
        runner_up=rival,
        control_date=control["date"] if control else "",
        control=ctl if control else "",
        strong=int(strong),
        code=code if strong else "",
        segment=seg if strong else "",
        time_et=hour if strong else "",
        url=url if strong else "",
        acd=panel.get((d, "acd"), {}).get("decision", ""),
    )

"""Check the adjacent dates before assigning a date to the current text."""

import sys
from collections import defaultdict
from datetime import date, timedelta

from documents import collect, doc
from frame import cov, read, root, save
from screen import records

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402


def main():
    pages = {
        r["rid"]: r
        for name in ("initial", "headings", "cnn_dating_older")
        for r in read(root / (name + ".csv"))
    }
    checks = read(root / "cnn_dating_notes.csv")
    dates = defaultdict(list)
    for c in checks:
        p = pages[c["rid"]]
        for n in [-1, 0, 1]:
            d = str(date.fromisoformat(p["proposal"]) + timedelta(days=n))
            dates[d].append(c["rid"])
    pool = defaultdict(list)
    for r in records():
        if r["date"] in dates:
            pool[r["date"]].append(r)
    collect({r["rid"] for v in pool.values() for r in v})
    out = []
    for d, keys in dates.items():
        for k in keys:
            p = pages[k]
            a = grams(doc(k)["text"])
            ranked = sorted(
                (
                    (
                        len(a & grams(doc(r["rid"])["text"])),
                        r["ref"],
                        r["time"],
                        r["show"],
                    )
                    for r in pool[d]
                    if r["ref"] != p["url"]
                ),
                reverse=True,
            )
            best = ranked[0]
            out.append(
                dict(
                    url=p["url"],
                    date=d,
                    peer=best[1],
                    time=best[2],
                    shared=best[0],
                    programs_100=len(
                        {
                            r[3]
                            for r in ranked
                            if r[0] >= 100 and r[3] and r[3] != p["code"]
                        }
                    ),
                )
            )
            print(k, d, best[0], best[1][-28:], best[2])
    save("cnn_dating_neighbors", out)


if __name__ == "__main__":
    main()

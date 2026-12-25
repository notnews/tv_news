"""Look for overwritten pages when the old URL predates the proposed story."""

import csv
import gzip
import json

from frame import private, read, root, save
from screen import records


def originals():
    known = {}
    for f in sorted(
        (private / "cnn-wayback/cdx").glob("transcripts_0?.json.gz")
    ):
        for stamp, url in json.load(gzip.open(f))[1:]:
            key = url.lower().split("/transcripts/")[-1]
            known[key] = min(known.get(key, (stamp, url)), (stamp, url))
    return known


def main():
    known = originals()
    seen = {
        r["url"]
        for name in ("initial", "headings", "cnn_dating_validation")
        for r in read(root / (name + ".csv"))
    }
    h = {int(r["idx"]): r for r in read(root / "headline.csv")}
    extra = []
    with (root / "scores.csv").open() as f:
        for i, (p, s) in enumerate(
            zip(records(), csv.DictReader(f), strict=True)
        ):
            u = p["ref"]
            if u in seen or p["date"] >= "2010" or p["words"] < 500:
                continue
            match = known.get(u.lower().split("/transcripts/")[-1])
            if not match:
                continue
            stamp = match[0][:8]
            day = p["date"]
            proposed = ""
            for k, w in (("day_first", "first"), ("day_second", "second")):
                if (
                    stamp < s[k].replace("-", "")
                    and int(s[w]) >= int(s["score"])
                    and s[k][4:] == day[4:]
                ):
                    proposed = s[k]
                    reason = k
                    break
            if not proposed and i in h:
                r = h[i]
                y = r["year"]
                if (
                    stamp < y + day[4:].replace("-", "")
                    and 1 <= int(y) - int(day[:4]) <= 3
                    and float(r["score"])
                    > max(float(r["own"]), float(r["runner_up"])) + 0.35
                ):
                    proposed = y + day[4:]
                    reason = "historical_headline"
            if proposed:
                extra.append(
                    dict(
                        url=u,
                        rid=p["rid"],
                        date=day,
                        proposal=proposed,
                        reason=reason,
                        sha=p["sha"],
                        code=p["show"],
                    )
                )
    print(len(extra))
    save("cnn_dating_older", extra)


if __name__ == "__main__":
    main()

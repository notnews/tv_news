"""Select displaced years using headline and dialogue scores."""

import csv
from datetime import date

from frame import cov, read, root, save
from queue_dates import hour
from screen import records


def main():
    head = {int(r["idx"]): r for r in read(root / "headline.csv")}
    seen = {r["url"] for r in read(root / "initial.csv")}
    dup = {r["url"] for r in read(cov / "cnn_unmarked_index.csv")} | {
        r["url"] for r in read(cov / "cnn_labels_encores.csv")
    }
    validation = {
        r["url"]: r for r in read(root / "cnn_dating_validation.csv")
    }
    for r in validation.values():
        r.update(headline_date="", headline_score="", own_headline_score="")
    out = []
    with (root / "scores.csv").open() as f:
        for i, (p, s) in enumerate(
            zip(records(), csv.DictReader(f), strict=True)
        ):
            if i not in head:
                continue
            h = head[i]
            day = h["year"] + p["date"][4:]
            try:
                when = date.fromisoformat(day)
            except ValueError:
                continue
            u = p["ref"]
            if u in validation:
                validation[u].update(
                    headline_date=day,
                    headline_score=h["score"],
                    own_headline_score=h["own"],
                )
                continue
            if u in dup or u in seen or p["words"] < 500 or not p["time"]:
                continue
            margin = float(h["score"]) - max(
                float(h["own"]), float(h["runner_up"])
            )
            near = any(
                s[k] and abs((date.fromisoformat(s[k]) - when).days) <= 2
                for k in ("day_first", "day_second")
            )
            if margin >= 0.15 and near:
                tag = "joint"
            elif (
                min(day, p["date"]) >= "2010"
                and margin >= 0.8
                and float(h["own"]) < 0.1
            ):
                tag = "headline"
            else:
                continue
            out.append(
                dict(
                    url=u,
                    code=p["show"],
                    date=p["date"],
                    time=p["time"],
                    proposal=day,
                    own=h["own"],
                    first=h["score"],
                    shows=h["shows"],
                    second=h["runner_up"],
                    runner="",
                    reason=tag,
                    rid=p["rid"],
                    sha=p["sha"],
                    listed=hour(p["date"], p["time"]),
                    suggested=hour(day, p["time"]),
                )
            )
    save("headings", out)
    save("cnn_dating_pages", read(root / "initial.csv") + out)
    save("cnn_dating_validation", list(validation.values()))
    print(len(out))


if __name__ == "__main__":
    main()

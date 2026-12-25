"""Select high-priority recording checks without looking at caption scores."""

import json
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from frame import cov, private, read, root, save


def copied(r, a, b):
    return a["hash"] == b["hash"] or (
        r["n"] >= 100
        and 10 * r["n"] >= 9 * max(r["x"], r["y"])
        and 10 * r["ordered"] >= 9 * max(a["words"], b["words"])
    )


def inputs():
    m = {
        int(i): r
        for i, r in json.loads((root / "meta.json").read_text()).items()
    }
    e = {r["url"] for r in read(cov / "cnn_repeats_pages.csv")}
    pairs = []
    with (root / "scores.jsonl").open() as f:
        for r in map(json.loads, f):
            i, j = r["i"], r["j"]
            if not copied(r, m[i], m[j]):
                continue
            if (m[i]["date"], m[i]["ref"]) > (m[j]["date"], m[j]["ref"]):
                i, j = j, i
                r["x"], r["y"] = r["y"], r["x"]
            pairs.append((i, j, r))
    return m, e, pairs


def main():
    m, e, pairs = inputs()
    sched = {
        (r["date"], r["show"])
        for r in read(private / "cnn-wayback/cnn_archive_panel.csv")
    }

    def priority(k):
        p = m[k]
        return p["date"] >= "2022-02-01" or (p["date"], p["show"]) in sched

    chosen = {
        k
        for i, j, r in pairs
        if m[i]["date"] < m[j]["date"]
        and m[j]["ref"] not in e
        and (priority(i) or priority(j))
        for k in (i, j)
    }
    samples = {}
    for i, j, r in sorted(
        pairs, key=lambda x: (m[x[1]]["date"], m[x[0]]["date"])
    ):
        a, b = m[i], m[j]
        if a["show"] != b["show"] or b["ref"] in e:
            continue
        day = datetime.fromisoformat(b["date"])
        quarter = day.year, (day.month - 1) // 3
        if (
            b["show"] == "cnnitm"
            and "2010" <= a["date"]
            and b["date"] < "2014"
            and (day - datetime.fromisoformat(a["date"])).days == 1
            and a["time"] == "13:00"
            and b["time"] == "15:00"
        ):
            samples.setdefault(("money", quarter), (i, j))
        if b["show"] == "abpu" and "2013" <= a["date"] < b["date"] < "2016":
            samples.setdefault(("travel", quarter), (i, j))
    extra = {k for pair in samples.values() for k in pair}
    save(
        "quarterly",
        [
            dict(
                series=group,
                year=y,
                quarter=q + 1,
                first=m[i]["ref"],
                second=m[j]["ref"],
            )
            for (group, (y, q)), (i, j) in sorted(samples.items())
        ],
    )
    year = (
        {
            k
            for i, j, r in pairs
            if m[j]["ref"] not in e
            and m[j]["show"] == "cnr"
            and "2012-03-01" <= m[i]["date"] < m[j]["date"]
            and m[i]["date"][4:] == m[j]["date"][4:]
            for k in (i, j)
        }
        - chosen
        - extra
    )
    chosen.update(extra)
    chosen.update(year)
    requests = []
    for k in sorted(chosen):
        p = m[k]
        if (p["date"] < "2012-03-01" and k not in extra) or not p["time"]:
            continue
        t = (
            datetime.fromisoformat(p["date"] + "T" + p["time"])
            .replace(tzinfo=ZoneInfo("America/New_York"))
            .astimezone(timezone.utc)
        )
        requests.append(dict(rid=k, hour=t.strftime("%Y%m%d_%H00")))
    print(len(requests), len({x["hour"] for x in requests}))
    save("requests", requests)
    save("year", [r for r in requests if r["rid"] in year])
    save("sample", [r for r in requests if r["rid"] in extra])


if __name__ == "__main__":
    main()

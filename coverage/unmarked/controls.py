"""Compare other pages in this hour and four weeks earlier."""

import json
from collections import defaultdict
from datetime import date

from find_pairs import ids
from frame import data, read, root, save
from measure import fetch
from reference import fp
from targets import inputs


def main():
    m, _, _ = inputs()
    selected = [int(r["rid"]) for r in read(root / "requests.csv")]
    codes = {m[k]["show"] for k in selected}
    hours = {(m[k]["date"], m[k]["time"][:2]) for k in selected}
    schedule = defaultdict(list)
    same = defaultdict(list)
    urls = {}
    for p in ids():
        hr = p["date"], p["time"][:2]
        k = p["rid"]
        if hr in hours:
            same[hr].append(k)
        if p["show"] in codes and p["words"] >= 500:
            schedule[p["show"]].append(
                (date.fromisoformat(p["date"]).toordinal(), p["time"], k)
            )
        if hr in hours or p["show"] in codes:
            urls[k] = p["ref"]
    decisions = {}
    required = set()
    for k in selected:
        a = m[k]
        d = date.fromisoformat(a["date"]).toordinal()
        options = [
            (abs(day - d + 28), t != a["time"], i)
            for day, t, i in schedule[a["show"]]
            if 14 <= d - day <= 42
        ]
        control = min(options)[2] if options else None
        peers = [i for i in same[a["date"], a["time"][:2]] if i != k]
        decisions[k] = dict(control=control, peers=peers)
        required.update(peers)
        if control is not None:
            required.add(control)
    (root / "controls.json").write_text(
        json.dumps(
            dict(
                decisions=decisions,
                urls={k: urls[k] for k in sorted(required)},
            )
        )
    )
    groups = defaultdict(set)
    for k in required:
        if not (root / "docs" / f"{k}.gz").exists():
            groups[k >> 16].add(k)
    for task in sorted(groups.items()):
        fetch(task)
    lookup = {}
    for group in range(fp.num_row_groups):
        fields = ["source", "source_row", "url"]
        for j, p in enumerate(
            fp.read_row_group(group, columns=fields).to_pylist()
        ):
            k = (group << 16) | j
            if k in m:
                assert p["url"] == m[k]["ref"]
                lookup[p["source"], str(p["source_row"])] = k
    results = []
    for f in sorted((data.parent / "lacc").glob("cnn-????.csv")):
        for r in read(f):
            k = lookup.get((r["best_source"], r["best_row"]))
            if k is None:
                continue
            p = m[k]
            if (
                p["date"] != r["date"]
                or not p["time"]
                or p["time"][:2] != r["time_et"][:2]
            ):
                continue
            if r["clock"] != "agree" or not r["runner_up"]:
                continue
            assert p["show"].lower() == r["best_code"].lower()
            results.append(
                dict(
                    url=p["ref"],
                    **{
                        v: r[v]
                        for v in (
                            "date time_et sha256 phrases "
                            "page_phrases shared runner_up"
                        ).split()
                    },
                )
            )
    save(
        "cnn_unmarked_lacc",
        sorted(results, key=lambda x: (x["date"], x["time_et"], x["url"])),
    )
    print(len(required), len(results))


if __name__ == "__main__":
    main()

"""Write the public, text-free pair evidence from private comparisons."""

import re

from frame import read, root, save
from measure import doc
from targets import inputs


def cue(text):
    for pattern, label in [
        (r"\bre-airing\b", "re_airing"),
        (r"\bencore\b", "encore"),
        (r"^repeat performance:", "repeat_performance"),
    ]:
        if re.search(pattern, text, re.I):
            return label
    return ""


def main():
    m, e, pairs = inputs()
    pages = set()
    out = []
    for i, j, r in pairs:
        a, b = m[i], m[j]
        pages.update((i, j))
        kind = (
            "exact"
            if a["body_sha"] == b["body_sha"]
            else "same_words" if a["hash"] == b["hash"] else "near_copy"
        )
        out.append(
            dict(
                url=b["ref"],
                other_url=a["ref"],
                match=kind,
                phrases=r["y"],
                other_phrases=r["x"],
                shared=r["n"],
                ordered=r["ordered"],
                probes=r["probes"],
            )
        )
    info = []
    for k in sorted(pages):
        p = m[k]
        info.append(
            dict(
                url=p["ref"],
                date=p["date"],
                time=p["time"],
                code=p["show"],
                segment=p["segment"],
                text_sha256=p["sha"],
                scored_sha256=p["body_sha"],
                tokens=p["words"],
                v7_copy=p["old"],
                notice=int(p["ref"] in e),
                cue=cue(doc(k)["subhead"]),
            )
        )
    info.sort(key=lambda a: (a["date"], a["url"]))
    save("cnn_unmarked_index", info)
    save(
        "cnn_unmarked_pairs",
        sorted(out, key=lambda r: (r["url"], r["other_url"])),
    )
    cross = {
        v
        for i, j, r in pairs
        if m[i]["date"] != m[j]["date"] and m[j]["ref"] not in e
        for v in [m[i]["ref"], m[j]["ref"]]
    }
    save(
        "cnn_unmarked_lacc",
        [r for r in read(root / "cnn_unmarked_lacc.csv") if r["url"] in cross],
    )
    save("cnn_unmarked_sample", read(root / "quarterly.csv"))
    selected = {int(x["rid"]): x["hour"] for x in read(root / "requests.csv")}
    save(
        "cnn_unmarked_hours",
        [dict(url=m[k]["ref"], utc=v) for k, v in selected.items()],
    )
    print(len(info), len(out), len(cross))


if __name__ == "__main__":
    main()

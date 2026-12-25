"""Look for copies on consecutive weekdays or the same date across years."""

from datetime import date

from frame import cov, read, root, save
from older import originals
from screen import records


def reason(a, b):
    if a["date"] == b["date"]:
        return
    if a["date"][4:] == b["date"][4:] and a["date"] < b["date"]:
        return "same_month_day_copy"
    first, second = [date.fromisoformat(x["date"]) for x in (a, b)]
    if (
        abs((first - second).days) != 1
        or max(first.weekday(), second.weekday()) >= 5
    ):
        return
    if a["code"] == b["code"] and (
        a["segment"] == b["segment"] or a["time"] == b["time"]
    ):
        return "weekday_copy"


def main():
    index = {p["url"]: p for p in read(cov / "cnn_unmarked_index.csv")}
    seen = {
        r["url"]
        for n in ("pages", "older", "validation")
        for r in read(root / f"cnn_dating_{n}.csv")
    }
    known = originals()
    out = {}
    for r in read(cov / "cnn_unmarked_pairs.csv"):
        if min(int(r["phrases"]), int(r["other_phrases"])) < 500:
            continue
        pair = [index[r[k]] for k in ("url", "other_url")]
        for x, y in [pair, pair[::-1]]:
            u = x["url"]
            if u in seen or u in out or x["date"] >= "2010":
                continue
            if u.lower().split("/transcripts/")[-1] not in known:
                continue
            tag = reason(x, y)
            if tag:
                out[u] = dict(
                    url=u,
                    peer=y["url"],
                    date=x["date"],
                    proposal="",
                    code=x["code"],
                    sha=x["text_sha256"],
                    reason=tag,
                )
    # Widen only to dates with a copy saved before the later story.
    shows = {"lad", "ltm", "cf", "ywt", "asb", "acd", "sitroom", "lol"}
    for r in read(cov / "cnn_unmarked_pairs.csv"):
        a, b = sorted(
            [index[r["url"]], index[r["other_url"]]], key=lambda x: x["date"]
        )
        u = a["url"]
        if (
            u in seen
            or u in out
            or a["date"] >= "2010"
            or a["date"] == b["date"]
        ):
            continue
        item = known.get(u.lower().split("/transcripts/")[-1])
        if not item or item[0][:8] >= b["date"].replace("-", ""):
            continue
        gap = (
            date.fromisoformat(b["date"]) - date.fromisoformat(a["date"])
        ).days
        if (
            360 <= gap <= 370
            or a["date"][-2:] == b["date"][-2:]
            or (
                a["segment"] == b["segment"]
                and a["code"] == b["code"]
                and a["code"] in shows
            )
        ):
            out[u] = dict(
                url=u,
                peer=b["url"],
                date=a["date"],
                proposal="",
                code=a["code"],
                sha=a["text_sha256"],
                reason="earlier_capture",
            )
    for r in records():
        if r["ref"] in out:
            out[r["ref"]]["rid"] = r["rid"]
    save("cnn_dating_paired", list(out.values()))
    print(len(out))


if __name__ == "__main__":
    main()

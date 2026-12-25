"""Review unmarked CNN dialogue matches without dropping a dated airing."""

import csv
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / f"cnn_unmarked_{name}.csv").open() as f:
        return list(csv.DictReader(f))


def save(name, rows):
    with (HERE / f"cnn_unmarked_{name}.csv").open("w") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def supports(shared, phrases):
    return int(shared) >= 300 and 5 * int(shared) >= int(phrases)


def receipts():
    positive = {}
    weak = {}
    for r in read("lacc"):
        if supports(r["shared"], r["page_phrases"]) and int(
            r["shared"]
        ) >= 2 * int(r["runner_up"]):
            positive[r["url"]] = "lacc:" + r["sha256"]
    for r in read("recordings"):
        n = int(r["shared"])
        if supports(n, r["phrases"]):
            positive[r["url"]] = r["recording"]
        elif (
            int(r["caption_phrases"]) >= 2500
            and n <= 100
            and 50 * n <= int(r["phrases"])
        ):
            weak[r["url"]] = r
    for r in read("clock"):
        if supports(r["shared"], r["phrases"]):
            positive[r["url"]] = r["recording"]
    return positive, {u: r for u, r in weak.items() if u not in positive}


def relation(a, b, r):
    n = int(r["shared"])
    sizes = [int(r[k]) for k in ("phrases", "other_phrases")]
    tokens = [int(x["tokens"]) for x in (a, b)]
    order = int(r["ordered"])
    if not (0 <= n <= min(sizes) and 0 <= order <= min(tokens)):
        raise ValueError("Impossible overlap")
    if a["scored_sha256"] == b["scored_sha256"]:
        kind = "exact"
    elif min(tokens) == order == max(tokens):
        kind = "same_words"
    elif (
        n >= 100 and 10 * n >= 9 * max(sizes) and 10 * order >= 9 * max(tokens)
    ):
        kind = "near_copy"
    else:
        raise ValueError("Pair below thresholds")
    if kind != r["match"] or (
        kind != "near_copy" and (n != max(sizes) or order != max(tokens))
    ):
        raise ValueError("Inconsistent match type")


def weekend(a, b):
    earlier = date.fromisoformat(a["date"])
    later = date.fromisoformat(b["date"])
    return (
        a["code"] == b["code"] == "cnnitm"
        and earlier.weekday() == 5
        and (later - earlier).days == 1
        and a["time"] == "13:00"
        and b["time"] == "15:00"
    )


def context(a, b):
    if b["cue"]:
        return b["cue"]
    if weekend(a, b):
        return "money_weekend"
    if a["code"] == b["code"] == "abpu":
        return "parts_unknown"
    if a["date"][4:] == b["date"][4:] and a["time"] == b["time"]:
        return "same_month_day_time"
    return ""


def difference(t, s):
    if not t or not s:
        return None

    def minutes(raw):
        hour, minute = map(int, raw.split(":"))
        return 60 * hour + minute

    return abs(minutes(t) - minutes(s))


def same_day(a, b):
    delta = difference(a["time"], b["time"])
    if min(int(a["tokens"]), int(b["tokens"])) < 100:
        return "short"
    if delta is None:
        return "clock_unknown"
    if delta <= 5:
        return "likely_duplicate_posting"
    return "separate_clock_times"


def decision(a, b, pos, weak):
    u, v = a["url"], b["url"]
    if int(b["tokens"]) < 100:
        return "non_dialogue"
    if min(int(a["tokens"]), int(b["tokens"])) < 500:
        return "short_segment"
    if u in pos and v in pos:
        return "both_recorded"
    if (u in weak and v in pos) or (v in weak and u in pos):
        return "recording_discrepancy"
    if u in weak or v in weak:
        return "check_recording"
    if context(a, b) in {
        "money_weekend",
        "parts_unknown",
        "re_airing",
        "encore",
        "repeat_performance",
    }:
        return "likely_repeat"
    if u in pos or v in pos:
        return "one_recorded"
    return "text_only"


def rank(a, r, pos):
    return (
        {"exact": 0, "same_words": 1, "near_copy": 2}[r["match"]],
        a["url"] not in pos,
        -int(r["shared"]),
        -int(r["ordered"]),
        a["date"],
        a["url"],
    )


def build():
    index = read("index")
    pages = {r["url"]: r for r in index}
    if len(index) != len(pages):
        raise ValueError("Duplicate page")
    pos, weak = receipts()
    groups = defaultdict(list)
    same = []
    seen = set()
    for r in read("pairs"):
        u, v = r["other_url"], r["url"]
        a, b = pages[u], pages[v]
        if (u, v) in seen or (a["date"], u) >= (b["date"], v):
            raise ValueError("Duplicate or unordered comparison")
        seen.add((u, v))
        relation(a, b, r)
        if a["date"] == b["date"]:
            if a["notice"] == b["notice"] == "0":
                same.append(
                    dict(
                        url=v,
                        other_url=u,
                        date=b["date"],
                        time=b["time"],
                        other_time=a["time"],
                        match=r["match"],
                        decision=same_day(a, b),
                    )
                )
        elif b["notice"] == "0":
            groups[v].append(r)
    results = []
    for v in sorted(groups, key=lambda v: (pages[v]["date"], v)):
        b = pages[v]
        pair = min(
            groups[v], key=lambda r: rank(pages[r["other_url"]], r, pos)
        )
        u = pair["other_url"]
        a = pages[u]

        def evidence(k):
            return pos.get(k, weak.get(k, {}).get("recording", ""))

        results.append(
            dict(
                date=b["date"],
                code=b["code"],
                time=b["time"],
                url=v,
                text_sha256=b["text_sha256"],
                match=pair["match"],
                other_date=a["date"],
                other_code=a["code"],
                other_time=a["time"],
                other_url=u,
                earlier_matches=len(groups[v]),
                already_flagged=int(bool(b["v7_copy"])),
                shared=pair["shared"],
                phrases=pair["phrases"],
                other_phrases=pair["other_phrases"],
                context=context(a, b),
                evidence=evidence(v),
                other_evidence=evidence(u),
                supported=int(v in pos),
                other_supported=int(u in pos),
                decision=decision(a, b, pos, weak),
            )
        )
    return results, same


def summary(rows):
    counts = defaultdict(Counter)
    for r in rows:
        counts[r["code"]][r["decision"]] += 1
        counts[r["code"]]["new"] += 1 - int(r["already_flagged"])
    labels = sorted({r["decision"] for r in rows})
    return [
        dict(
            code=k,
            pages=sum(c[v] for v in labels),
            new_flags=c["new"],
            **{v: c[v] for v in labels},
        )
        for k, c in sorted(counts.items())
    ]


def lookup():
    # A conflict can point backward or forward. The first URL is not
    # necessarily the date on which the material actually aired.
    index = {p["url"]: p for p in read("index")}
    pos, weak = receipts()
    items = defaultdict(dict)
    for r in read("pages"):
        items[r["url"]].update(
            reuse_decision=r["decision"], reuse_comparison_url=r["other_url"]
        )
    for r in read("alternatives"):
        items[r["url"]].update(
            reuse_decision="additional_near_copy",
            reuse_comparison_url=r["other_url"],
        )
    for r in read("conflicts"):
        items[r["url"]]["reuse_conflict_url"] = r["other_url"]
    for r in read("same_day"):
        if r["decision"] == "likely_duplicate_posting":
            u, v = r["url"], r["other_url"]
            for key, peer in ((u, v), (v, u)):
                items[key].setdefault("reuse_posting_peer", peer)
    for r in read("clock"):
        if pos.get(r["url"]) == r["recording"]:
            items[r["url"]]["reuse_time_proposed"] = r["advertised"]
    for u in set(pos) | set(weak):
        items[u]["reuse_recording_status"] = (
            "supported" if u in pos else "weak"
        )
        if u in pos:
            items[u]["reuse_recording"] = pos[u]
        else:
            items[u]["reuse_recording"] = weak[u]["recording"]
    result = {u: (index[u]["text_sha256"], r) for u, r in items.items()}
    for r in read("primary"):
        if (
            "/acd/" in r["url"]
            and r["recording"].startswith("CNNW_20170210_")
            and supports(r["shared"], r["phrases"])
        ):
            result[r["url"]] = (
                r["text_sha256"],
                dict(
                    reuse_date_proposed="2017-02-09",
                    reuse_recording=r["recording"],
                    reuse_recording_status="supported",
                ),
            )
    return result


def metadata(page, item):
    sha, fields = item
    if page["text_sha256"] != sha:
        raise ValueError("Page does not match the reviewed V7 text")
    return fields


def alternatives():
    with (HERE / "cnn_repeats_pages.csv").open() as f:
        earlier = {r["url"]: r for r in csv.DictReader(f)}
    pages = {p["url"]: p for p in read("index")}
    grouped = defaultdict(list)
    for r in read("pairs"):
        url = r["url"]
        if url not in earlier or earlier[url]["decision"] not in {
            "edited",
            "excerpt",
        }:
            continue
        if pages[r["other_url"]]["date"] < pages[url]["date"]:
            grouped[url].append(r)
    out = []
    for u, pairs in sorted(grouped.items()):
        r = min(
            pairs,
            key=lambda r: (
                -int(r["shared"]),
                pages[r["other_url"]]["date"],
                r["other_url"],
            ),
        )
        out.append(
            dict(
                **r,
                previous=earlier[u]["decision"],
                previous_url=earlier[u]["other_ref"],
            )
        )
    return out


if __name__ == "__main__":
    rows, same = build()
    save("alternatives", alternatives())
    save("pages", rows)
    save("same_day", same)
    save("summary", summary(rows))

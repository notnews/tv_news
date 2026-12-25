"""Look for same-date substitutes before retaining any missing CNN dialogue."""

import gzip
import hashlib
import re
import sys
from collections import defaultdict

import pyarrow as pa
import pyarrow.parquet as pq
from bs4 import BeautifulSoup
from cnn_unmarked import read, receipts
from find_pairs import ids
from frame import cov, root, save
from prior import previous
from reference import rows

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402

# Limit the supplement to named programs on the domestic feed.
programs = {
    "cnc": "CNN_News_Central",
    "cnr": "CNN_Newsroom",
    "sitroom": "The_Situation_Room",
    "cg": "The_Lead_With_Jake_Tapper",
    "es": "Early_Start",
    "ctmo": "CNN_This_Morning",
    "nday": "New_Day",
    "acd": "Anderson_Cooper_360",
    "ebo": "Erin_Burnett_OutFront",
    "cnnt": "CNN_Tonight",
    "pmt": "Piers_Morgan",
    "fzgps": "Fareed_Zakaria_GPS",
    "ath": "At_This_Hour",
}


def halves(identifier):
    f = root / "captures" / (identifier + ".html.gz")
    soup = BeautifulSoup(gzip.open(f).read(), "html.parser")
    parts = [[], []]
    seen = set()
    for c in soup.select("div.tvcol"):
        t = c.select_one("div.snipin.nosel")
        if not t:
            continue
        m = re.fullmatch(
            "/start/([0-9]+)/end/([0-9]+)",
            c.select_one('a[href^="/start/"]')["href"],
        )
        assert m, (identifier, c.select_one('a[href^="/start/"]')["href"])
        a, b = map(int, m.groups())
        if a >= 3600:
            continue
        assert (
            0 <= a < b <= a + 60
            and a not in seen
            and b <= (a // 1800 + 1) * 1800
        )
        seen.add(a)
        parts[a // 1800].append(t.get_text(" ", strip=True))
    return [(" ".join(x), len(x)) for x in parts]


def dated(days):
    needed = defaultdict(set)
    for r in ids():
        if r["date"] in days:
            needed[r["rid"] >> 16].add(r["rid"] % 65536)
    texts = defaultdict(list)
    for g, idx in sorted(needed.items()):
        for j, r in rows(g):
            if j in idx:
                texts[str(r["url_date"])].append((r["url"], r["text"]))
    for r in previous():
        if r["date"] in days:
            texts[r["date"]].append((r["ref"], r["text"]))
    return texts


def main():
    pos, weak = receipts()
    data = {p["url"]: p for p in read("index")}
    conflicts = defaultdict(list)
    for r in read("pairs"):
        u, v = r["url"], r["other_url"]
        if data[u]["notice"] == "1" or data[u]["date"] == data[v]["date"]:
            continue
        if u in pos and v in weak:
            conflicts[v].append(u)
        if v in pos and u in weak:
            conflicts[u].append(v)
    chosen = defaultdict(list)
    for u in conflicts:
        chosen[weak[u]["recording"]].append(u)
    days = {data[u]["date"] for u in conflicts}
    docs = dated(days)
    print(len(days), len(chosen), len(conflicts), flush=True)
    output = []
    additions = []
    issues = []
    for rec, affected in sorted(chosen.items()):
        day = data[affected[0]]["date"]
        assert all(data[u]["date"] == day for u in affected)
        refs = [(url, grams(t)) for url, t in docs[day]]
        for u in sorted(affected):
            v = min(conflicts[u])
            name = programs.get(data[u]["code"])
            issues.append(
                dict(
                    url=u,
                    date=day,
                    code=data[u]["code"],
                    time=data[u]["time"],
                    text_sha256=data[u]["text_sha256"],
                    recording=rec,
                    shared=weak[u]["shared"],
                    other_url=v,
                    other_date=data[v]["date"],
                    other_evidence=pos[v],
                    named_program=int(
                        bool(name and rec.split("_", 3)[3].startswith(name))
                    ),
                )
            )
        for j, (txt, minutes) in enumerate(halves(rec)):
            c = grams(txt)
            overlap = [(len(c & x), url) for url, x in refs]
            n, peer = max(overlap)
            total = len(c.intersection(set().union(*(x for u, x in refs))))
            codes = {
                data[u]["code"]
                for u in affected
                if data[u]["code"] in programs
                and rec.split("_", 3)[3].startswith(programs[data[u]["code"]])
            }
            status = "review"
            if n >= 500 and 5 * n >= len(c):
                status = "existing_dialogue"
            elif minutes < 25 or len(c) < 2000:
                status = "limited_captions"
            elif (
                len(c) >= 2000
                and total <= 200
                and 20 * total <= len(c)
                and len(codes) == 1
            ):
                status = "caption_candidate"
            elif (
                20 * total <= 3 * len(c)
                and 10 * n <= len(c)
                and len(codes) == 1
            ):
                status = "possible_addition"
            row = dict(
                minutes=minutes,
                date=day,
                recording=rec,
                offset_seconds=j * 1800,
                code=next(iter(codes)) if len(codes) == 1 else "",
                compared=len(refs),
                phrases=len(c),
                best_ref=peer if n else "",
                shared=n,
                shared_any=total,
                words=len(txt.split()),
                sha256=hashlib.sha256(txt.encode()).hexdigest(),
                decision=status,
            )
            output.append(row)
            if status in ("caption_candidate", "possible_addition"):
                additions.append(
                    dict(
                        **row,
                        stop_seconds=(j + 1) * 1800,
                        source="https://archive.org/details/" + rec,
                        text=txt
                    )
                )
    save("cnn_unmarked_conflicts", issues)
    save("cnn_unmarked_windows", output)
    if additions:
        pq.write_table(
            pa.Table.from_pylist(additions),
            root / "cnn_unmarked_candidates.parquet",
            compression="zstd",
        )
    print("windows", len(output), "candidates", len(additions))


if __name__ == "__main__":
    main()

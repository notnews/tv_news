"""Recheck conflicting single-page dates against the original website."""

import gzip
import hashlib
import json
import sys
from datetime import datetime, timezone

import requests
from cnn_transcripts.parsers import parse_transcript
from frame import cov, private, read, root, save

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402

folder = root / "recheck"
folder.mkdir(exist_ok=True)


def main():
    records = []
    checks = read(root / "cnn_unmarked_conflicts.csv")
    group = {
        (r["date"], r["show"])
        for r in read(private / "cnn-wayback/cnn_archive_panel.csv")
        if r["n_transcripts"] == "1"
    }
    windows = {
        r["recording"]
        for r in read(root / "cnn_unmarked_windows.csv")
        if r["decision"] in ("possible_addition", "caption_candidate")
    }
    byurl = {
        r["ref"]: i
        for i, r in json.loads((root / "meta.json").read_text()).items()
    }
    for r in checks:
        day, show = r["date"], r["code"]
        if (day, show) not in group or r["recording"] not in windows:
            continue
        old = json.load(
            gzip.open(root / "docs" / (byurl[r["url"]] + ".gz"), "rt")
        )
        audio = (root / "captures" / (r["recording"] + ".txt")).read_text()
        tag = day[2:4] + day[5:7] + "/" + day[-2:] + "/" + show + ".01"
        cdx = (
            private
            / "cnn-wayback/cdx"
            / ("transcripts_" + day[2:4] + ".json.gz")
        )
        ts, u = min(
            (a, b)
            for a, b in json.load(gzip.open(cdx))[1:]
            if tag in b.lower()
        )
        for name, ref, url in [
            ("wayback", f"https://web.archive.org/web/{ts}id_/{u}", u),
            ("live", r["url"].replace("http:", "https:"), r["url"]),
        ]:
            path = folder / (day + "_" + name + ".gz")
            if not path.exists():
                res = requests.get(ref, timeout=35)
                res.raise_for_status()
                path.write_bytes(gzip.compress(res.content))
            raw = gzip.open(path).read()
            try:
                html = raw.decode()
            except UnicodeDecodeError:
                html = raw.decode("windows-1252", errors="replace")
            item = parse_transcript(
                html,
                url,
                datetime.fromtimestamp(path.stat().st_mtime, timezone.utc),
            )
            fields = grams(item.text)
            records.append(
                dict(
                    date=day,
                    code=show,
                    url=r["url"],
                    ref=ref.replace("id_/", "/"),
                    html_sha256=hashlib.sha256(raw).hexdigest(),
                    printed=str(item.aired_date),
                    phrases=len(fields),
                    same_page=len(fields & grams(old["text"])),
                    recording=r["recording"],
                    caption_shared=len(fields & grams(audio)),
                )
            )
            print(
                day,
                name,
                len(fields),
                records[-1]["same_page"],
                records[-1]["caption_shared"],
                flush=True,
            )
    save("cnn_unmarked_recheck", records)


if __name__ == "__main__":
    main()

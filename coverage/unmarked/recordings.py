"""Compare both dated CNN texts and comparison texts to saved captions."""

import gzip
import hashlib
import json
import sys
from collections import defaultdict

from archive_news_cc.parse import parse_captions
from frame import cov, read, root, save

sys.path.insert(0, str(cov.resolve()))
from cnn_dialogue import grams  # noqa: E402


def body(i):
    if i is None:
        return set()
    with gzip.open(root / "docs" / f"{i}.gz", "rt") as f:
        return grams(json.load(f)["text"])


def main():
    m = json.loads((root / "meta.json").read_text())
    table = json.loads((root / "controls.json").read_text())
    selected = defaultdict(list)
    for r in read(root / "requests.csv"):
        selected[r["hour"]].append(r["rid"])
    results = []
    cache = root / "record_scores"
    cache.mkdir(exist_ok=True)
    for file in sorted((root / "captures").glob("*.html.gz")):
        identifier = file.name.removesuffix(".html.gz")
        check = cache / (identifier + ".json")
        if check.exists():
            results.extend(json.loads(check.read_text()))
            continue
        start = len(results)
        raw = gzip.open(file).read()
        assert identifier.encode() in raw
        t = file.with_suffix("").with_suffix(".txt")
        if not t.exists():
            t.write_text(parse_captions(raw))
        text = t.read_text()
        c = grams(text)
        for i in selected[identifier.split("_", 1)[1][:13]]:
            a = body(i)
            p = table["decisions"][i]
            control = body(p["control"])
            matches = [(len(c & body(k)), k) for k in p["peers"]]
            shared, k = max(matches, default=(0, None))
            results.append(
                dict(
                    url=m[i]["ref"],
                    recording=identifier,
                    html_sha256=hashlib.sha256(raw).hexdigest(),
                    phrases=len(a),
                    caption_phrases=len(c),
                    shared=len(a & c),
                    control=table["urls"].get(str(p["control"]), ""),
                    control_phrases=len(control),
                    control_shared=len(c & control),
                    peer=table["urls"].get(str(k), ""),
                    peer_shared=shared,
                )
            )
        check.write_text(json.dumps(results[start:]))
    save("cnn_unmarked_recordings", results)
    print("comparisons", len(results))


if __name__ == "__main__":
    main()

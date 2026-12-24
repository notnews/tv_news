"""Build a restricted text patch and a text-free list of changed V7 rows."""

import hashlib
import json
import re
import sys
from pathlib import Path

from build import save

KING = "https://transcripts.cnn.com/show/lkl/date/2003-11-25/segment/00"


def half(text):
    words = text.split()
    n = len(words)
    middle = n // 2
    if n < 200 or n % 2 or words[:middle] != words[middle:]:
        return None
    # Preserve the original line breaks and paragraph boundaries.
    spans = re.finditer(r"\S+", text)
    return text[: next(m.end() for i, m in enumerate(spans, 1) if i == n // 2)]


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def repair(source, target, king):
    import pyarrow as pa
    import pyarrow.parquet as pq

    if target.exists():
        raise FileExistsError(target)
    assert king["final"] == KING and king["aired"] == "2003-11-25"
    assert king["title"] == "CNN Larry King Live"
    restored = half(king["text"])
    assert restored and len(restored.split()) == 8559
    columns = [
        "url",
        "url_date",
        "code",
        "segment",
        "wordcount",
        "text",
        "text_sha256",
        "source",
        "source_row",
    ]
    patch = []
    index = []
    for b in pq.ParquetFile(source).iter_batches(
        batch_size=512, columns=columns
    ):
        for r in b.to_pylist():
            n = r["wordcount"]
            day = str(r["url_date"])
            if (day, r["code"], r["segment"]) == ("2003-11-25", "lkl", "00"):
                assert (
                    r["text"].strip()
                    == "EDITORS NOTE: PORTIONS OF THIS INTERVIEW "
                    "HAVE BEEN EDITED."
                )
                replacement = restored
                reason = "restored"
            elif n >= 200 and n % 2 == 0:
                replacement = half(r["text"])
                if replacement is None:
                    continue
                assert len(replacement.split()) * 2 == n
                reason = "repeated_halves"
            else:
                continue
            assert digest(r["text"]) == r["text_sha256"]
            audit = dict(
                date=day,
                code=r["code"],
                segment=r["segment"],
                source=r["source"],
                source_row=r["source_row"],
                action=reason,
                old_words=n,
                words=len(replacement.split()),
                url=r["url"],
                replacement_url=KING if reason == "restored" else "",
            )
            index.append(audit)
            patch.append(
                dict(
                    **audit,
                    old_sha256=r["text_sha256"],
                    text_sha256=digest(replacement),
                    text=replacement,
                    retrieved_at=(
                        king["fetched"] if reason == "restored" else None
                    )
                )
            )
    assert (
        len(patch)
        == len({(r["source"], r["source_row"]) for r in patch})
        == 404
    )
    assert sum(r["action"] == "restored" for r in patch) == 1
    table = pa.Table.from_pylist(patch)
    pq.write_table(table, target)
    assert pq.read_table(target).equals(table)
    save("cnn_repairs.csv", index)


if __name__ == "__main__":
    repair(
        Path(sys.argv[1]),
        Path(sys.argv[2]),
        json.loads(Path(sys.argv[3]).read_text()),
    )

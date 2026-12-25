"""Read sibling inputs and write intermediates beside the private scripts."""

import csv
from pathlib import Path

root = Path(__file__).resolve().parent
if root.name == "unmarked" and root.parent.name == "coverage":
    raise RuntimeError("Run from a private copy as described in BUILD.md")
cov = Path("../tv_news/coverage")
private = cov / "private"
data = Path("../cnn_transcripts/data/zenodo")


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def save(name, rows):
    tmp = root / (name + ".tmp")
    with tmp.open("w") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    tmp.replace(root / (name + ".csv"))

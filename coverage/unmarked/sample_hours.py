"""Look up the prespecified quarterly pairs on the available domestic feed."""

import json
import sys

from frame import read, root
from retrieve import fetch, search


def main():
    name = sys.argv[1]
    hours = sorted({r["hour"] for r in read(root / f"{name}.csv")})
    selected = set()
    for feed in ["CNNW_", "CNN_"]:
        missing = sorted(
            set(hours) - {x.split("_", 1)[1][:13] for x in selected}
        )
        for n in range(0, len(missing), 18):
            batch = missing[slice(n, n + 18)]
            selected.update(
                i
                for i in search(batch, feed)
                if i.split("_", 1)[1][:13] in batch
            )
    print(len(selected), flush=True)
    (root / f"{name}_ids.json").write_text(json.dumps(sorted(selected)))
    for i in sorted(selected):
        fetch(i)


if __name__ == "__main__":
    main()

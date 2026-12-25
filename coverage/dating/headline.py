"""Score alternate years from other programs’ headlines."""

import csv
import re
from collections import defaultdict
from datetime import date, timedelta

import numpy as np
import pyarrow.parquet as pq
from sklearn.feature_extraction.text import TfidfVectorizer

from frame import data, root


def main():
    table = pq.read_table(
        data / "cnn-transcripts.parquet",
        columns=["url_date", "code", "subhead"],
    )
    dates = table["url_date"].to_pylist()
    codes = np.unique(
        [(s or "").lower() for s in table["code"].to_pylist()],
        return_inverse=True,
    )[1]
    order = defaultdict(list)
    for i, day in enumerate(dates):
        order[day.month, day.day].append(i)
    words = [
        re.split(r"\baired\b", s or "", flags=re.I)[0]
        for s in table["subhead"].to_pylist()
    ]
    x = TfidfVectorizer(
        min_df=3,
        max_df=0.05,
        stop_words="english",
        ngram_range=(1, 2),
        binary=True,
        dtype=np.float32,
    ).fit_transform(words)
    print(x.shape, x.nnz, flush=True)
    years = np.array([d.year for d in dates])
    with (root / "headline.csv").open("w") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(
            ["idx", "year", "score", "shows", "own", "own_shows", "runner_up"]
        )
        for (month, day), group in sorted(order.items()):
            when = date(2000, month, day)
            others = []
            for offset in [-1, 0, 1]:
                target = when + timedelta(days=offset)
                others.extend(order[target.month, target.day])
            other = np.array(others)
            # Keep the strongest witness per program. A single reused
            # headline cannot take the place of independent programs.
            a = (x[group] @ x[other].T).tocoo()
            src = np.array(group)[a.row]
            dst = other[a.col]
            dy = years[dst].copy()
            if month in (1, 12):
                for k, j in enumerate(dst):
                    if month == 1 and dates[j].month == 12:
                        dy[k] += 1
                    if month == 12 and dates[j].month == 1:
                        dy[k] -= 1
            good = (
                (codes[src] != codes[dst])
                & (codes[dst] != 0)
                & (a.data >= 0.08)
            )
            keys = (a.row[good] * 32 + dy[good] - 1999) * 256 + codes[
                dst[good]
            ]
            idx = np.argsort(keys)
            if not len(idx):
                continue
            keys = keys[idx]
            cuts = np.flatnonzero(np.r_[True, keys[:-1] != keys[1:]])
            vals = np.minimum(
                0.40, np.maximum.reduceat(a.data[good][idx], cuts)
            )
            groups = keys[cuts] // 256
            points = np.flatnonzero(np.r_[True, groups[:-1] != groups[1:]])
            totals = np.add.reduceat(vals, points)
            counts = np.diff(np.r_[points, len(groups)])
            rows = defaultdict(list)
            for key, n, c in zip(groups[points], totals, counts):
                row, year = divmod(int(key), 32)
                rows[group[row]].append(
                    (round(float(n), 4), int(c), year + 1999)
                )
            for i, v in rows.items():
                own = next((r for r in v if r[2] == years[i]), (0, 0, 0))
                alts = sorted(
                    [r for r in v if r[2] != years[i] and r[1] >= 2],
                    reverse=True,
                )
                if not alts:
                    continue
                top = alts[0]
                out.writerow(
                    [
                        i,
                        top[2],
                        top[0],
                        top[1],
                        own[0],
                        own[1],
                        alts[1][0] if len(alts) > 1 else 0,
                    ]
                )


if __name__ == "__main__":
    main()

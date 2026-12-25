"""Check for lost or newly evidenced calendar rows without changing them."""

from frame import private, read, root, save


def main():
    panel = {
        (r["show"], r["date"]): r
        for r in read(private / "cnn-wayback/cnn_archive_panel.csv")
    }
    assert len(panel) == 39391
    out = []
    for r in read(root / "cnn_dating_decisions.csv"):
        if not (r["reviewed_date"] or r["version"]):
            continue
        for key in ("date", "reviewed_date"):
            if not r[key]:
                continue
            p = panel.get((r["code"], r[key]))
            out.append(
                dict(
                    url=r["url"],
                    code=r["code"],
                    side=key,
                    date=r[key],
                    scheduled=int(bool(p)),
                    transcripts=p["n_transcripts"] if p else "",
                    represented=p["with_archive"] if p else "",
                )
            )
    save("cnn_dating_calendar", out)


if __name__ == "__main__":
    main()

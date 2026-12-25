"""Keep date judgments separate from the fixed CNN calendar."""

from collections import Counter, defaultdict

from frame import private, read, root, save


def main():
    conflicts = read(root / "cnn_unmarked_conflicts.csv")
    flagged = Counter((r["date"], r["code"]) for r in conflicts)
    captures = defaultdict(set)
    for r in conflicts:
        captures[r["date"], r["code"]].add(r["recording"])
    amounts = defaultdict(Counter)
    for r in read(root / "cnn_unmarked_windows.csv"):
        if r["decision"] in ("caption_candidate", "possible_addition"):
            amounts[r["date"], r["code"]][r["decision"]] += 1
    special = {
        (
            "2016-02-09",
            "ebo",
        ): "New Hampshire primary. Both halves match special 01.",
        (
            "2016-02-09",
            "cnnt",
        ): "New Hampshire primary. Both halves match special 05.",
        (
            "2016-02-09",
            "acd",
        ): "New Hampshire primary. Special 02 matches this hour. "
        "AC360 matches February 9, 2017.",
        (
            "2016-03-11",
            "es",
        ): "Debate analysis followed by a special early New Day. "
        "All four Early Start pages match March 11, 2019.",
        (
            "2016-07-21",
            "acd",
        ): "Republican convention. Both halves match special 02.",
    }
    for r in read(root / "cnn_unmarked_primary.csv"):
        if r["recording"].startswith("CNNW_2016"):
            captures["2016-02-09", "acd"].add(r["recording"])
    out = []
    for r in read(private / "cnn-wayback/cnn_archive_panel.csv"):
        k = r["date"], r["show"]
        if k not in amounts and k not in special:
            continue
        n = int(r["n_transcripts"])
        if k in special:
            decision = "other_program"
            reason = special[k]
        elif n == flagged[k]:
            decision = "use_captions"
            reason = (
                "The only website page matches another date. "
                "Captions cover both halves."
            )
            assert sum(amounts[k].values()) == 2 and n == 1
        else:
            decision = "review_segments"
            reason = (
                "Other V7 pages remain. "
                "Assess the candidate windows separately."
            )
        out.append(
            dict(
                date=k[0],
                code=k[1],
                previously_supported=r["with_archive"],
                pages=n,
                flagged_pages=flagged[k] or int(k in special),
                narrow=amounts[k]["caption_candidate"],
                additional=amounts[k]["possible_addition"],
                decision=decision,
                reason=reason,
                recordings=" ".join(sorted(captures[k])),
            )
        )
    assert len(out) == 36
    save("cnn_unmarked_calendar", out)


if __name__ == "__main__":
    main()

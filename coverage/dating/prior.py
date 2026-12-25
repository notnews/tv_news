"""Use the existing CNN archive search and accepted supplemental texts."""

import pyarrow.parquet as pq

from frame import private


def previous():
    for f in (
        "cnn-v7/cnn_additions.parquet",
        "cnn-sources/cnn_source_additions.parquet",
        "cnn-newsbank/cnn_newsbank_additions.parquet",
        "cnn-eleven/cnn_wayback_additions.parquet",
        "cnn-wayback/cnn_archive_texts.parquet",
        "cnn-outside/cnn_outside_texts.parquet",
    ):
        for r in pq.read_table(private / f).to_pylist():
            if f.startswith("cnn-wayback/") and r["decision"] not in (
                "recovered",
                "additional_page",
            ):
                continue
            if f.startswith("cnn-outside/") and r["decision"] != "retain":
                continue
            if r.get("decision") == "other_code":
                continue
            ref = r.get("ref") or r.get("page") or r.get("recording")
            yield dict(
                ref=ref,
                date=str(r["date"]),
                text=r["text"],
                show=r["show"],
                segment=r.get("segment", ""),
                origin=f.split("/")[0],
            )

# Rebuild the CNN date check

The public tables are sufficient to recompute the decisions with `python3 coverage/cnn_dating.py` and run `python3 -m unittest discover -s coverage` from tv_news. The notes are manual inputs. Only a recording comparison or a reviewed note can add a proposed correction. Validate new data against the notes before updating the snapshot.

## Search rules

1. Use the [same V7 inputs](../unmarked/BUILD.md), including the repair patch. The phrase index keeps a deterministic sample of about one in 16 distinct four-word hashes per page. Hashes can collide. Use these only to find candidates. The sparse matrix retains probes on 2 to 20 pages. A page from another nonblank program code contributes if it shares at least two probes. Count the strongest page per code up to six points. Require two codes for alternate dates. Rank by total, then distinct codes, then later date.
2. Skip earlier paired pages, encore notices, missing times and pages shorter than 500 normalized words. A dialogue candidate must beat its listed date. Keep the same month and day in another year, or require a lead of six over both the listed date and the next alternative for a matching day number. Also keep leads of 12 for scheduled pages pointing forward at least two days. Include one known AC360 control.
3. Compare headline words and two-word combinations using scikit-learn TF-IDF, which gives more weight to uncommon terms. Remove the suffix starting at Aired. Use binary counts, English stop words, at least three pages per term and at most 5% of pages. Compare the same month and day and its neighbors on a leap-year calendar. This misses some February 28 to March 1 links. Require cosine similarity of .08, cap each other code at .40 and require two codes for an alternate year. Add unselected pages if the lead is at least .15 and one of the two dialogue dates is within two days, or both years are 2010 or later, the lead is at least .8 and the listed score is below .1. In the pages file, `own`, `first` and `second` refer to headline scores for `headline` and `joint`, dialogue scores otherwise.
4. Use the actual words for the [comparisons](../cnn_dating.md). Recordings start in the Eastern clock hour converted to UTC, with CNNW first and an early CNN fallback. The earlier-start search uses CNNW. It can include unrelated shows. The peers file uses V7 and prior accepted supplements. The neighbors file uses V7 alone. Dialogue comparisons use distinct five-word sequences of lowercased ASCII letters and digits.
5. For older versions, use the earliest indexed legacy capture at the matching path through 2009. Extend the initial set with pages of at least 500 words where a capture predates the candidate. Check either of the first two dialogue alternatives at the same month and day with at least the listed score, or a headline lead above .35 pointing one to three years ahead. Compare versions sharing under 20% of the smaller phrase set against all V7 pages that day, other V7 pages sharing at least two probes occurring on at most 250 pages, and prior supplements. This can miss partial copies. Check the printed date, capture timestamp and story before treating a version as recovered.

6. Check early V7 pairs outside the previous queues. Include the earlier URL of a same-month-and-day pair across years or either side of a consecutive weekday pair with the same code and matching segment or time. Require at least 500 phrases per page. For a final check, include early copies saved before the later page when dates are 360 to 370 days apart, share a day number, or match on segment in selected recurring shows. See paired.py for the codes. In this group the peer is evidence of repeated text, so the search leaves the date proposal blank. Only reviewed differences join the decisions table.
7. Save the actual replay address for redirects on the same CNN path. The requested timestamp stays in attempts. The comparison labels use at least 90% of the larger set for similar text, under 20% of the smaller for different text, and partial otherwise. An earlier capture can disprove a first appearance even when it cannot date the broadcast. Check versions against the manual notes and the calendar before counting anything.

## Restricted run

Use a fresh private directory P with at least 4 GB free. Copy these scripts there with cnn_dating.py, cnn_dating_notes.csv, cnn_dialogue.py, cnn_labels.py, cnn_repeats.py, cnn_unmarked.py and their supporting CSV inputs from coverage. The private supplement includes these inputs. Use the sibling fox_news_transcripts checkout as working directory. Set P to an absolute path. Use Python 3.11 or later with NumPy, SciPy and PyArrow. The CNN parser and archive_news_cc use the sibling CNN environment. The V7 file, local repair patch, prior texts in prior.py, cnn-wayback panel and legacy CDX files are required. Keep intermediate outputs private.

```sh
.venv/bin/python "$P/reference.py"
.venv/bin/python "$P/screen.py"
.venv/bin/python "$P/queue_dates.py"
uv run --no-project --with scikit-learn --with pyarrow python "$P/headline.py"
.venv/bin/python "$P/second.py"
.venv/bin/python "$P/older.py"
.venv/bin/python "$P/paired.py"
.venv/bin/python "$P/documents.py" initial headings cnn_dating_older cnn_dating_paired
```

The following steps use public Archive and Wayback responses. Cached files are reused. New lookups may change results. Preserve snapshot receipts separately. The comparison skips the peer calculation when its CSV exists. Use a clean directory when inputs change.

```sh
cd ../cnn_transcripts
export PYTHONPATH=../archive_news_cc/src
uv run --no-sync --with internetarchive python "$P/retrieve.py" initial
uv run --no-sync --with internetarchive python "$P/retrieve.py" headings
uv run --no-sync --with internetarchive python "$P/parse_recordings.py"
.venv/bin/python "$P/history.py"
cd ../fox_news_transcripts
.venv/bin/python "$P/compare.py"
(cd ../cnn_transcripts && uv run --no-sync --with internetarchive python "$P/lead.py")
.venv/bin/python "$P/neighbors.py"
.venv/bin/python "$P/recover.py"
python3 "$P/cnn_dating.py"
python3 "$P/panel.py"
.venv/bin/python "$P/cnn_labels.py" --attach ../cnn_transcripts/data/zenodo/cnn-transcripts.parquet "$P/rebuilt.parquet"
```

The CSV `rid` encodes the original parquet row group times 65,536 plus its zero-based offset. It is local to this release. Use the original URL and source hash as durable keys. Keep the default exported dates unless the analysis explicitly uses proposed dates.

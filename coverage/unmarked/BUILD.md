# Reproducing the CNN unmarked repeat review

The [public report](../cnn_unmarked.md) explains the judgments. From tv_news, `python3 coverage/cnn_unmarked.py` rebuilds the summaries and classifications using only the published CSVs. The source comparisons below require restricted inputs.

Use a fresh **private** folder as P. Copy the Python scripts in this directory into P, together with cnn_unmarked.py, cnn_labels.py, cnn_repeats.py, test_cnn_unmarked.py, cnn_labels_{changes,duplicates,encores,similar}.csv and cnn_repeats_{pages,parts}.csv from coverage/. The supplement already includes those files. The scripts write alongside themselves. Keep intermediate text out of GitHub.

Use the sibling fox_news_transcripts checkout as working directory and set P to an absolute path. The calculation uses Python 3.11 or later, NumPy, RapidFuzz, PyArrow and Beautiful Soup. The caption parser uses the existing archive_news_cc package. It reads the original cnn_transcripts/data/zenodo/cnn-transcripts.parquet, the CNN LACC inventories, and tv_news/coverage/private input files. These include the V7 patch, the supplemental texts listed in prior.py, the earlier CNN panel and recording inventory. Allow about 1 GB for intermediates plus 2 GB free space. The reference index resumes by row group. Start fresh after input changes.

```sh
.venv/bin/python "$P/reference.py"
.venv/bin/python "$P/find_pairs.py"
.venv/bin/python "$P/measure.py"
python3 "$P/targets.py"
.venv/bin/python "$P/controls.py"
.venv/bin/python "$P/prepare.py"
```

The next four commands request public Internet Archive data. Skip these with a saved captures/ directory. New responses may differ from the snapshot.

```sh
cd ../cnn_transcripts
PYTHONPATH=../archive_news_cc/src uv run --no-sync --with internetarchive python "$P/retrieve.py"
PYTHONPATH=../archive_news_cc/src uv run --no-sync --with internetarchive python "$P/sample_hours.py" sample
PYTHONPATH=../archive_news_cc/src uv run --no-sync --with internetarchive python "$P/sample_hours.py" year
PYTHONPATH=../archive_news_cc/src uv run --no-sync --with internetarchive python "$P/clock_check.py"
cd ../fox_news_transcripts
```

The primary and recheck scripts below also make network requests unless the cached search, recording and website responses are available. The website comparison uses the cnn-wayback/cdx index. Rebuild caption comparisons, metadata and the two tiers of candidate additions. Use a fresh output filename for the metadata. Avoid reusing the cached record_scores/ or caption text files when changing inputs or parsing rules.

```sh
(cd ../cnn_transcripts && PYTHONPATH=../archive_news_cc/src uv run --no-sync --with internetarchive python "$P/recordings.py")
python3 "$P/cnn_unmarked.py"
.venv/bin/python "$P/windows.py"
.venv/bin/python "$P/primary_pages.py"
(cd ../cnn_transcripts && PYTHONPATH=../archive_news_cc/src uv run --no-sync --with internetarchive python "$P/primary.py")
(cd ../cnn_transcripts && .venv/bin/python -B "$P/recheck.py")
python3 "$P/panel.py"
.venv/bin/python "$P/cnn_labels.py" --attach ../cnn_transcripts/data/zenodo/cnn-transcripts.parquet "$P/rebuilt.parquet"
python3 -m unittest discover -s "$P" -p test_cnn_unmarked.py
```

The [published pair table](../cnn_unmarked_pairs.csv) includes three earlier notice matches with closer length comparators. The original notice judgments stay available for comparison. Do not sum the two studies or count matched pairs as missing dates.

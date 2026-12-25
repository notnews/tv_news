# Coverage by channel

[CNN coverage](cnn_wayback.md) · [CNN handoffs](cnn_handoffs.md) · [CNN historical recovery](cnn_history.md) · [CNN source comparison](cnn_sources.md) · [CNN V7](cnn_v7.md) · [CNN evening study](cnn.md) · [Fox News](fox_news.md) · [What Vanderbilt can establish](vanderbilt.md)

The unit in both release summaries is a **program-date**. If two pages cover a program on one scheduled date, the date counts once. An excerpt can establish that some text exists. It cannot establish how much of the episode survives.

For a range of years, sum the numerator and denominator separately before dividing. A missing program-year row means that the release calendar has no expected dates for that combination. A zero in a row means the calendar includes dates but the indicated source contributes none.

The [historical CNN review](cnn_history.md) adds five NewsBank transcripts. The [11 follow-up searches](cnn_handoffs.md) recovered two archived King editions on one date. The [systematic archive search](cnn_wayback.md) adds another 19 program-dates. Use the [latest program-year counts](cnn_wayback_years.csv) for the combined collection.

The [CNN archive follow-up](cnn_outside.md) checks another 2,104 pages outside the scheduled dates. Its [title corrections](cnn_outside_titles.csv) apply to the V7 program field. Neither changes the calendar counts.

The [CNN program label audit](cnn_labels.md) checks all 206 codes, identifies reused titles and shows how four program-date decisions affect coverage.

The [CNN repeat review](cnn_repeats.md) identifies 1,182 likely transcript copies among 1,302 encore notices. Another 73 reuse earlier material but warrant separate records. The schedule stays unchanged.

The [CNN search beyond encore notices](cnn_unmarked.md) finds 1,490 earlier text matches missed by the V7 exact-copy flag. Recording checks separate likely reruns from date errors and identify missing half-hours.

The [CNN date review](cnn_dating.md) recovers 17 earlier transcripts from Wayback. Recordings support three date corrections and contextual evidence supports 28 more. Scheduled program-date counts are unchanged.

The [CNN recovery study](cnn_sources.md) adds 61 program-dates to the first V7 review. Its [program-year counts](cnn_sources.csv) and [worklist](cnn_open.csv) distinguish named-program text from evidence of other programming in the same hour.

The [Fox recovery study](fox_recovery.md) adds a [program-year table](fox_recovery.csv) of gains, exclusions and remaining gaps. It uses the same Fox dates as the release summary. The [early interview follow-up](fox_early.md) adds 603 dates, with [page-level receipts](fox_early_pages.csv) and [updated counts](fox_early.csv). The [restricted V3.5 archive](https://doi.org/10.5281/zenodo.25598030) includes the recovered texts and decisions. Start with `EARLY-V3.5.md` for the combined selection.

## Cite a result

Link to the channel page and cite the underlying release named there. For a fixed reference, open the page on GitHub and press **y** to pin its URL to a commit. Report the program set, period, text source and denominator with the result.

## Reproduce the tables

The CSVs can be read without the restricted source files. For the 16-program study, follow the [V7 instructions](cnn_v7.md#reproduce). To rebuild the two original summaries with research access, extract `inventory/broadcasts.csv` from the Fox V3.4 inventory. Keep the CNN V6 revision 2 coverage ZIP intact. Run the following from the project root with Python 3.9 or later.

```sh
python3 coverage/build.py /path/to/inventory/broadcasts.csv /path/to/CNN-coverage-2010-2024-revision-2.zip
python3 -m unittest discover -s coverage
```

The script rejects duplicate program-date keys. It writes only program-year counts. The tests check the published totals and how overlapping sources contribute.

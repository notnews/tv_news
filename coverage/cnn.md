# CNN evening transcript coverage, 2010–2024

[Counts by program and year](cnn.csv) · [CNN transcripts](https://github.com/notnews/cnn_transcripts) · [V6 release](https://doi.org/10.5281/zenodo.25476484)

The [16-program V7 review](cnn_v7.md) extends this comparison and preserves the V6 counts below. It also documents text corrections that leave the date counts unchanged.

The [original Harvard collection](https://doi.org/10.7910/DVN/ISDPJU) contains text on **9,070 of 9,845 scheduled weekday program-dates (92%)**. Excluding 372 dates where CNN supplied only non-airing notices gives **9,070 of 9,473 (96%)**. The V6 audit identifies 11 additional dates with text.

| Program | Scheduled | Notice only | After exclusions | Original text | With additions |
|---|---:|---:|---:|---:|---:|
| Anderson Cooper 360 | 3,913 | 150 | 3,763 | 3,656 | 3,658 |
| Erin Burnett OutFront | 3,457 | 73 | 3,384 | 3,296 | 3,299 |
| CNN Tonight and Don Lemon Tonight | 2,475 | 149 | 2,326 | 2,118 | 2,124 |

## When to keep a notice

A non-airing notice can apply to just one hour. On April 26, 2019, [CNN's notice](https://transcripts.cnn.com/show/cnnt/date/2019-04-26/segment/01) refers to 11 p.m. The [10 p.m. recording](https://archive.org/details/CNNW_20190427_020000_CNN_Tonight_With_Don_Lemon) opens with Don Lemon introducing the program. Keep the full weekday denominator when preemptions and schedule changes are part of the question.

## Reading the data

The source is `coverage.csv` in `CNN-coverage-2010-2024-revision-2.zip`. The series codes are `acd`, `ebo` and `cnnt` in table order. The calendar includes each series only during its scheduled periods.

- `scheduled` includes all weekday program-dates. Subtract `notice_only` to obtain `adjusted`.
- `original` counts dates with a text page. Dates with both text and a notice count.
- `additional` counts previously unrepresented dates with a restoration or supplement. Add it to `original` to obtain `combined`.

These figures describe three series. They cannot establish coverage of CNN's entire day or distinguish an original hour from a repeat.

## When an apparent gap is a repeat

A separate review of 23 *Anderson Cooper 360* recording flags from February 2022 through March 15, 2025 found 20 at 11 p.m. Eastern. All 20 have strong dialogue overlap with the 8 p.m. recording on the same date. Between 38% and 80% of the later recording's distinct five-word sequences appear in the earlier one. The preceding available 8 p.m. CNN transcript shares less than 1% in every case. Treat those 20 as provisionally resolved for episode recovery and keep both hours for an exposure study. This selected sample cannot establish a repeat rate.

For June 3, 2022, compare [8 p.m.](https://archive.org/details/CNNW_20220604_000000_Anderson_Cooper_360) with [11 p.m.](https://archive.org/details/CNNW_20220604_030000_Anderson_Cooper_360). About 65% of the late phrases occur in the earlier captions and 61% in [CNN’s 8 p.m. transcript](https://transcripts.cnn.com/show/acd/date/2022-06-03/segment/01). The [June 2 transcript](https://transcripts.cnn.com/show/acd/date/2022-06-02/segment/01) matches about 0.2%. The match persists in every quarter of the late recording. Ads and edits can differ.

The three 8 p.m. flags also have readable captions. Two match the CNN pages for [February 8, 2023](https://transcripts.cnn.com/show/acd/date/2023-02-08/segment/01) and [September 23, 2024](https://transcripts.cnn.com/show/acd/date/2024-09-23/segment/01). The [June 9, 2023 recording](https://archive.org/details/CNNW_20230610_000000_Anderson_Cooper_360) opens with a handoff to Cooper and Tapper and identifies the show. We found no strong same-day page match in the research copy. Keep that as caption evidence only. None of these decisions changes the V6 counts above.

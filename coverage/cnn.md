# CNN evening transcript coverage, 2010–2024

[Counts by program and year](cnn.csv) · [CNN transcripts](https://github.com/notnews/cnn_transcripts) · [V6 release](https://doi.org/10.5281/zenodo.25476484)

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

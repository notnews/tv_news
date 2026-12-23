# Fox News transcript coverage, 2003–2022

[Counts by program and year](fox_news.csv) · [Fox News transcripts](https://github.com/notnews/fox_news_transcripts) · [V3.4 release](https://doi.org/10.5281/zenodo.25551634)

The Fox website collection contains a transcript or excerpt on **22,870 of 46,744 scheduled program-dates (49%)** across 30 programs. Including matching caption candidates brings the count to **30,469 (65%)**. Use the first figure when describing the text distributed in the website collection.

| Source added in order | New program-dates | Cumulative |
|---|---:|---:|
| Fox website | 22,870 | 22,870 |
| Internet Archive captions | 5,540 | 28,410 |
| UCLA captions | 2,059 | 30,469 |

## Why the source matters

For *The Five*, the website supplies text on 2,297 of 2,995 scheduled dates. Archive captions identify 677 additional dates. A researcher using only the website download would still need to obtain those captions separately.

A caption candidate requires a matching program, date and scheduled start hour. A partial transcript or an incorrect recording label can qualify. The calendar retains possible preemptions. Caption collections span different periods, so the number of additional dates also depends on which years were searched.

## Reading the data

The source is [the V3.4 caption inventory](https://github.com/notnews/fox_news_transcripts/blob/main/data/README.md#caption-inventory), specifically `inventory/broadcasts.csv` in `fox-inventory.zip`. The `show` field retains the release's program identifiers.

- `scheduled` counts expected program-dates. `website` counts those with a positive `n_transcripts`.
- `archive_added` counts positive `slot_with_text` on dates without website text. `ucla_added` counts positive `ucla_slot_text` on dates still unmatched.
- `any_text` sums those three contributions. A blank slot count supplies no evidence. It can mean the hour could not be tested.

Changing the order changes the credit each caption source receives. It leaves the total unchanged.

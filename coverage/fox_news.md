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

## How to read an apparent gap

Check the program and the hour separately. Keep the original schedule fixed, then attach each recording, transcript or excerpt with its own identifier. These examples illustrate why the release counts above stay separate from later case reviews.

| What might look missing | Evidence | How to count it |
|---|---|---|
| Program inside a longer recording | On September 25, 2015, [Pope Francis in America](https://archive.org/details/FOXNEWSW_20150925_210000_Pope_Francis_in_America) includes a *Special Report* opening about John Boehner. | Credit the identified program segment. Keep the earlier hour separate. |
| Changed airtime | On January 1, 2015, [the 5 p.m. recording](https://archive.org/details/FOXNEWSW_20150101_220000_The_OReilly_Factor) opens a Watters special. [The 8 p.m. listing](https://archive.org/details/FOXNEWSW_20150102_010000_The_Man_Who_Killed_Usama_Bin_Laden) names a different program. | Count the special once. Leave the scheduled hour in the calendar. |
| Different editions of one show | On November 10, 2015, [10 p.m. Hannity](https://archive.org/details/FOXNEWSW_20151111_030000_Hannity) examines campaign issues. The [1 a.m. recording](https://archive.org/details/FOXNEWSW_20151111_060000_Hannity) covers the debate. The [4 a.m. recording](https://archive.org/details/FOXNEWSW_20151111_090000_Hannity) also carries the recap. | Keep three airings and provisionally count two distinct editions. |
| A disputed website date | The [Schweizer transcript](https://www.foxnews.com/transcript/peter-schweizer-reveals-george-stephanopoulos-deep-ties-to-the-clintons) says May 19, 2015. Fox's [video index](https://www.foxnews.com/html-video-sitemap/2015/may/19) gives the [clip](https://www.foxnews.com/video/4243580346001) an image filename ending in 051815 and a timestamp equivalent to 11:07 p.m. Eastern on May 18. | Preserve the printed date and mark May 18 as likely. Check the May 19 evening broadcast separately. |

For an episode study, compare dialogue with both the proposed match and competing dates. A compilation can reuse several interviews and add new commentary. For a study of exposure, retain every airing. For a study of transcript length, distinguish an excerpt from a longer version even when both cover the same date.

# What Vanderbilt can establish

[Annual counts](vanderbilt_years.csv) · [Daily records](vanderbilt_days.csv) · [Historical Fox check](vanderbilt_historical_check.csv) · [Fox recovery](fox_recovery.md) · [CNN excerpt comparison](cnn_sources.md#source-limits) · [CNN release](cnn.md)

Use a dated Vanderbilt excerpt to corroborate dialogue. A blank date leaves the airing unknown. A calendar title alone can identify the wrong program. The Vanderbilt files provide no basis for treating a full network day, or even a whole hour of dialogue, as recovered.

## Three different records

1. **Recordings.** Vanderbilt's [collection guide](https://researchguides.library.vanderbilt.edu/tvnews/collection-details) describes selected evening programs, with different weekday and weekend series. Its [FAQ](https://researchguides.library.vanderbilt.edu/tvnews/home) distinguishes Fox recording from public segment listings. It describes limited indexing from 2005 through May 2021 and a change to automated segmentation on June 1, 2021. Earlier material does appear in some exports. The FAQ describes a historical limitation. It cannot tell us exactly which dates the current site will return.
2. **Public calendar.** On December 24, 2026 we retrieved 256 months from January 2004 through April 2025 using the [Vanderbilt calendar client’s endpoint](https://github.com/notnews/vandy_tv_news_abstracts/blob/main/src/vandy_tv_news/spiders/broadcasts.py). All responses were below the 1,000-row request limit. Eight one-day checks reproduced the corresponding monthly IDs. We counted distinct dates with regular listings (type 1), recording specials (type 2) and explicit preemption notices (type 4) separately. A date can contain multiple types. Two Fox dates have two regular IDs each. We could read the calendar, but three requests for detailed records returned HTTP 401. We could not check current segment contents or physical holdings through that route.
3. **Local exports.** We independently parsed the [historical and recent collections](https://github.com/notnews/vandy_tv_news_abstracts) stored as `vandy.csv` and `vandy_2020_2025.jsonl`. The former contains 52,782 FNC Evening News rows on 3,231 dates, including placeholders, plus separate specials and other Fox labels. In 2015 it has FNC specials and zero FNC Evening News rows. In 2020 the newer file has 10 Fox evening dates while the calendar now lists 331. That difference of 321 dates cannot tell us when records were added or whether a particular video is available.

## How often a regular listing appears

From February 1, 2022 through March 15, 2025 there were 1,139 calendar days. The earlier count of **2,419 calendar records** checks out. Of these, 1,986 are regular entries, 399 are specials and 34 are preemption notices. The table counts each regular date once per network. This comparison measures the reach of two sources. It makes no assumption that a specific show should have aired on every date.

| Network | Public calendar | Recent export | Both | Calendar only | Export only |
|---|---:|---:|---:|---:|---:|
| Fox | 973 | 974 | 973 | 0 | 1 |
| CNN | 1,013 | 1,020 | 1,012 | 1 | 8 |

**A shared gap.** Neither source has regular evening entries for either network from March 29 through April 30, 2024. The April calendar does contain three Fox specials and one CNN special. The [April 15 daily response](https://7itm2l2dz8.execute-api.us-east-1.amazonaws.com/prod/broadcasts/calendar?startDate=2024-04-15&endDate=2024-04-15&size=1000) illustrates the distinction. We cannot infer a joint recording outage. On [February 5, 2024](https://archive.org/details/FOXNEWSW_20240205_230000_Special_Report_With_Bret_Baier), the Archive captions include Bret Baier’s opening and sign-off even though neither Vanderbilt source lists the regular Fox program.

**A title mismatch.** All 153 matched weekend *Fox Report* dates below carry the calendar title *Special Report with Bret Baier*. On [July 17, 2022](https://7itm2l2dz8.execute-api.us-east-1.amazonaws.com/prod/broadcasts/calendar?startDate=2022-07-17&endDate=2022-07-17&size=1000), calendar ID `2daXvlto3H` has that label. The local introduction identifies Bryan Llenas filling in for Jon Scott on *Fox Report*. The [Archive recording](https://archive.org/details/FOXNEWSW_20220717_220000_Fox_Report_With_Jon_Scott) shares 196 of 681 excerpt phrases, versus four a week earlier. CNN has a similar problem. [July 15, 2024](https://7itm2l2dz8.execute-api.us-east-1.amazonaws.com/prod/broadcasts/calendar?startDate=2024-07-15&endDate=2024-07-15&size=1000) lists *Anderson Cooper 360*, but the local opening names *The Situation Room*. Preserve source labels and record the supported identity separately.

## What “Vanderbilt only” meant in the Fox Report check

We reproduced the [historical comparison](https://github.com/notnews/fox_news_transcripts/blob/main/data/README.md) from printed segment times. The rule accepts a date when a majority of FNC Evening News segments start in the printed 6 p.m. hour. This is a proxy for the program. On 1,399 scheduled dates in 2010–2013, 1,039 had both this signal and a matching recording in the expected slot, 316 had only the slot, 42 had only Vanderbilt and two had neither.

Of the 486 rows on the 42 Vanderbilt-only dates, 477 have empty abstracts, eight have preliminary notices and one has a notice about availability. Only **11 of the 1,081 accepted dates** had any description beyond a placeholder. None of those 11 was among the 42 Vanderbilt-only dates. In the wider recovery study, **30 of those 42 have UCLA captions, one has text from another airing and 11 remain unresolved**. For example, on February 19 and 20, 2010 the export has one preliminary notice each (IDs 969291 and 969292). Both say the complete show is in the collection. This is evidence for a recording, even though no dialogue appears in the export. A 7,971-word UCLA caption names the show on the 19th. The 20th remains open. The original comparison tells us which catalogs have entries. We need separate evidence for text.

Across the full Fox panel, all 814 unresolved dates classified as `abstract` have at least one nonblank description after removing notices. On 22 of those dates only one description survives, and on 12 only two survive. All 452 classified as `listing` have zero surviving descriptions. Both categories stay outside text coverage.

## How much text survives

Among 9,212 retained Fox segments in 2021–2022, 9,108 end in three dots and 6,506 have exactly 502 characters. In 2024 some descriptions include long lists of names. One Fox segment on May 31 (legacy ID 1491908) repeats the first name Emmanuel 601 times. Word counts alone can overstate the amount of dialogue. A printed midnight start can also be a placeholder. We use the date and the content, without deriving Eastern airtime from that field.

| Fox 2020–2022 check | Program-dates |
|---|---:|
| Scheduled weekday Special Report and weekend Fox Report | 1,096 |
| Recent export contains a dated entry | 560 |
| Entry and a selected Archive caption available | 390 |
| Also has a comparison date with 150 or more words | 385 |
| Passes the original match rule | 382 |
| Passes with the strongest available comparison within two weeks | 379 |

The 385 comparisons are all from 2021–2022. The median caption has 7,507 words and the median Vanderbilt extract has 1,228. For the median pair, about 54% of distinct five-word sequences in the extract occur in the caption. In the other direction the median is about 9%. This asymmetry is why we use the excerpts for identification. Neither percentage estimates the share of airtime recovered.

## Checks on false matches

We independently recomputed the 592 document comparisons, including 202 reading documents, and the Vanderbilt fields for the 269 pilot recordings. The original rule requires at least 80 shared distinct five-word sequences, at least 15% of the dated excerpt's sequences and at least five times the overlap on a comparison day. The comparison uses the first available extract of at least 150 words one through four weeks earlier, then one or two weeks later.

* Across 2,207 comparisons with other available dates one, seven or fourteen days away in either direction, none cleared both absolute and proportional thresholds. Taking the largest alternative overlap for each pair instead of the original comparison removes three matches.
* Across 2,127 substantial captions labeled as other shows on 384 of the 385 dates, none cleared those two thresholds. We held the date fixed so the same news stories could occur in both shows.
* Removing everything from a `Persons:` marker onward and keeping at most 500 characters per line leaves all 385 decisions unchanged. Seven of eight flagged *Special Report* recordings in the later pilot also match after trimming. The eighth lacks a Vanderbilt comparison.
* Of 198 website reading documents with a comparison date, only 16 passed. A short article may describe a different segment of the same show. The caption comparison rate cannot be applied to those articles.

**Effect on Fox coverage.** Only three dates need the Vanderbilt match to support an otherwise weak caption attribution. They are May 6 and June 24, 2022 for *Special Report* and July 17, 2022 for *Fox Report*. All three survive the stricter check. Removing this evidence changes 37,400 supported dates to 37,397. It has no effect on the 46,744 scheduled dates. Vanderbilt contributes no separate full transcripts to the count.

The checks establish content agreement in the observed sample. Both text sources can reflect the same underlying broadcast or caption feed. The comparisons cannot establish independent transcription quality, coverage of unobserved dates, or complete holdings.

## Reading the annual table

Rows cover complete calendar years except 2025, which ends April 30. `days` counts civil dates. `nightly`, `special` and `preemption_notice` count dates of the corresponding calendar types. `historical` counts FNC Evening News dates in the older file and `description` requires a nonblank abstract after screening out preliminary, temporary and unabstracted notices. `recent` counts dates in the newer file, `recent_words150` requires 150 retained words, and `both`, `calendar_only` and `export_only` compare recent dates with regular calendar dates. `segments`, `retained` and `ellipsis` count segment rows before filtering, after filtering and ending in three dots. The final five fields reproduce the Fox comparison above. Blank cells indicate periods or networks outside a check. The [daily table](vanderbilt_days.csv) also gives regular listing IDs, raw titles, the scheduled program for the Fox comparison and retained word counts. The [historical check](vanderbilt_historical_check.csv) reports all FNC Evening News rows, starts in the printed 6 p.m. hour, descriptions surviving the notice filter, membership in the original Fox Report comparison, accepted segment count, expected recording slot match and final recovery decision. The verification scripts are in `vanderbilt-checks.zip` in the [restricted V3.5 release](https://doi.org/10.5281/zenodo.25598030).

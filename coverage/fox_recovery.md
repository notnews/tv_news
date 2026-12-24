# Recovering Fox News transcripts, 2003–2022

[Program-year table](fox_recovery.csv) · [Release counts](fox_news.md) · [Aggregation code](recovery.py)

**Update.** A [second search for early interviews](fox_early.md) adds 603 dates and brings the combined count to **38,003 of 46,744**. The figures below preserve the first review so readers can trace the change.

We found usable text for **37,400 of 46,744 scheduled program-dates (about 80%)** across 30 programs. Text can be an excerpt. The denominator keeps every date in the [V3.4 inventory](https://doi.org/10.5281/zenodo.25551634), including possible preemptions and dates based on assumed schedules. This is a research estimate for multiple collections. The website release itself supplies 22,870 dates.

## What changed

The original inventory identified 30,469 dates with website text or a caption candidate. The review added **7,481** and withheld **550**. Of those withheld, 531 had text with weak evidence that the expected show was actually on. The rest had unusable text or conflicting evidence. The balance varies by program.

| Program | Scheduled | Inventory | Gained | Held back | Supported |
|---|---:|---:|---:|---:|---:|
| Special Report | 5,218 | 3,543 | 642 | 50 | 4,135 |
| Hannity | 3,645 | 2,928 | 589 | 39 | 3,478 |
| The Five | 2,995 | 2,974 | 9 | 34 | 2,949 |
| Fox Report | 4,895 | 3,152 | 20 | 124 | 3,048 |

For example, *The Five* was already well represented. Checking the dialogue reduced the count. For *Special Report*, retrieving previously unexamined captions made a much bigger difference.

## How to count a date once

Take the first available source below. The preferred in-slot caption can come from either collection. Stronger evidence of identity takes priority. The counts indicate which source supplied the selected text, and overlapping sources can contain additional material.

| Selected evidence | Dates | CSV column |
|---|---:|---|
| Reading collection, including website pages, licensed documents and previously reviewed captions | 23,580 | `reading` |
| Internet Archive caption | 11,404 | `archive_added` |
| UCLA caption | 2,285 | `ucla_added` |
| Second search of the same Eastern date | 131 | `other_airing_added` |
| **Any of these** | **37,400** | `supported` |

**Pages.** The corrected website index represents 23,387 scheduled dates (`extended_website`, included in `reading`). The latest pass restored 395 previously excluded pages and changed 162 dates and 15 program assignments. Page changes need not add dates. A longer version can replace an excerpt in the reading collection.

On June 2, 2014, the [Bergdahl discussion](https://www.foxnews.com/transcript/mixed-reactions-over-swap-of-5-gitmo-detainees-for-sgt-bergdahl) was indexed under *MediaBuzz*. The opening identifies *The Five*. A separately collected transcript of *The Five* matches 8,401 of the page's 8,446 distinct five-word sequences. Among the screened alternatives, no competing program-date matched 60 sequences. We retained the original assignment in the local crosswalk.

**Captions.** We checked saved files and searched 7,799 Archive recordings for uncovered dates. Of those, 7,706 returned nonblank text. The main caption screen requires at least 2,000 words after normalization, at least 15% common English words and at least 80% distinct five-word sequences. These are screens for badly damaged text. A match also needs evidence of identity, such as a recurring title, presenter introduction, sign-off, repeated speaker labels or corroborating dialogue. Conflicts can rule a recording out. See [the two Fox Report examples](fox_news.md#two-checks-that-change-what-counts).

**[Vanderbilt](vanderbilt.md).** Only 385 of 1,096 scheduled dates had both texts and a usable comparison date. All 385 were in 2021–2022. We compared dated Evening News excerpts with *Fox Report* and *Special Report* captions in 2020–2022. In 382 of 385 comparisons with a usable nearby-week control, at least 80 distinct five-word sequences matched, covering at least 15% of the excerpt's sequences and at least five times the control count. Five more comparisons lacked a control. On [June 24, 2022](https://archive.org/details/FOXNEWSW_20220624_220000_Special_Report_With_Bret_Baier), 331 of 1,077 sequences matched, versus five for June 17. This check supported three otherwise weak attributions. Excluding these would leave 37,397 supported dates. These are selected comparisons. Collections can share caption sources, and this rate cannot establish accuracy elsewhere.

**Sensitivity.** Set aside the 579 in-slot decisions relying on recurring speakers (`speaker_only`) and all 131 second-search decisions. That leaves **36,690 dates, about 78%**. The second search found 65 same-day recordings at other hours, 54 without a fixed expected hour, 11 rechecked in-slot recordings and one segment in a file containing two shows. Overnight leads alone earn no credit. Even a strong match can include ads, missing sections or transcription errors.

## Where the 9,344 remaining dates stand

Each date has one primary reason. Other evidence can coexist. None of these categories by itself proves a lost episode.

| Reason | Dates | What the evidence supports |
|---|---:|---|
| `stems` | 3,574 | A derived word index offers a lead. Original wording is unavailable from the index. |
| `abstract` | 814 | Vanderbilt has a segment description for that date. |
| `listing` | 452 | The historical Vanderbilt entry has no substantive description. A notice may still report a recording. |
| `weak_identity` | 1,124 | Text exists but a label, host or isolated cue is insufficient. |
| `other_program` | 682 | Conflicting evidence, a different recording label or a reviewed substitution. Only some are established preemptions. |
| `unusable` | 135 | Empty, short, repetitive or otherwise suspect text. |
| `timing_or_review` | 64 | Another hour, related material or an unresolved review. |
| `unmatched` | 2,499 | No usable match or more specific disposition in these sources. |

Of these dates, **7,281 precede July 2, 2009**, the start of the Archive period in this inventory. The [follow-up](fox_early.md) leaves 6,678 early gaps, including 1,524 with NewsBank document numbers to pursue. For a recent program, inspect the weak matches and schedule conflicts first.

## Airing versus episode

**A program inside another file.** On July 4, 2022, the [5 p.m. file labeled The Five](https://archive.org/details/FOXNEWSW_20220704_210000_The_Five) covers the Highland Park shooting. In the [10 p.m. holiday recording](https://archive.org/details/FOXNEWSW_20220705_020000_An_Independence_Day_Celebration), Dana Perino introduces *The Five*, the program returns after a break and the panel signs off before Lawrence Jones introduces the next special. We retained that 6,254-word section for the program-date and left the 5 p.m. airing unresolved for the regular show. A taped reference to five o’clock inside the later program cannot establish when viewers saw it.

**A title may be obsolete.** The [April 24, 2023 file](https://archive.org/details/FOXNEWSW_20230425_000000_Tucker_Carlson_Tonight) still bears Tucker Carlson’s name. The opening identifies *Fox News Tonight*. [Fox’s announcement](https://press.foxnews.com/2023/04/24/fox-news-media-and-tucker-carlson-part-ways) dates the change to that evening. This example falls outside the table.

**A show may move.** The [February 23, 2022 Gutfeld recording](https://archive.org/details/FOXNEWSW_20220224_040000_Gutfeld) opens with Shannon Bream covering Ukraine. A [contemporary report](https://www.forbes.com/sites/andymeek/2022/02/24/fox-news-jennifer-griffin-if-you-look-in-putins-eyes-you-see-someone-who-has-gone-completely-mad/) describes the change. We kept the expected date and attributed no *Gutfeld!* text to that recording.

A later example outside the table shows why it helps to check adjacent hours. On August 19, 2024, the [11 p.m. Eastern file](https://archive.org/details/FOXNEWSW_20240820_030000_Gutfeld) carries convention coverage. The opening appears in [the midnight file](https://archive.org/details/FOXNEWSW_20240820_040000_Fox_News_at_Night) and the sign-off in [the 1 a.m. file](https://archive.org/details/FOXNEWSW_20240820_050000_Fox_News_Democracy_2024). Keep all three clock hours. Link the episode to the last two.

The `episode_added` column marks **40 of the remaining dates** with related episode material from clips, dated events or repeats. They remain outside `supported`. Conversely, 19 pairs of dated captions show strong evidence of repeats across dates. We kept both airings. A further 50 pairs share material but need review. These searches cannot establish a network-wide count of unique episodes.

## Reproduction and scope

[recovery.py](recovery.py) aggregates an access-restricted research panel and verifies the release totals for each program and year. With the panel, run `python3 coverage/recovery.py /path/to/fox_panel.csv` from the project root. The public tests check the aggregate identities and example decisions. They cannot reconstruct the underlying text matches without the source collections.

Use `inventory + gained - held_back = supported` and `scheduled - supported = remaining`. Sum counts across years before dividing. Cite this table separately from the website release and pin the GitHub link to a commit. [V3.5](https://doi.org/10.5281/zenodo.25598030) preserves the six V3.4 downloads and adds this panel in `fox-recovery.zip` and the follow-up in `fox-early.zip`.

# Recovering early Fox interviews

[Page receipts](fox_early_pages.csv) · [Program-year counts](fox_early.csv) · [Counting code](early.py) · [Original review](fox_recovery.md)

**603 additional dates have readable Fox dialogue.** The prior review found some text on 37,400 scheduled dates and left 9,344 open. Of those gaps, 7,280 preceded July 1, 2009. One more fell on July 1. We use July 2, the start of the Archive inventory, as the cutoff. The follow-up leaves 6,678 early gaps and raises the combined estimate to **38,003 of 46,744**. Partial interviews count. The number of scheduled dates stays fixed.

| Program | Early gaps | Newly supported dates | Of these, corroborated by processed text | Still open early | Open with NewsBank record numbers |
|---|---:|---:|---:|---:|---:|
| The Big Story | 1,271 | 284 | 243 | 987 | 363 |
| The Beltway Boys | 290 | 150 | 54 | 140 | 26 |
| Special Report | 1,002 | 135 | 125 | 867 | 316 |
| Hannity & Colmes | 458 | 17 | 13 | 441 | 187 |
| Fox News Watch | 259 | 13 | 11 | 246 | 73 |
| At Large | 544 | 2 | 0 | 542 | 0 |
| On the Record | 523 | 2 | 1 | 521 | 180 |
| Fox News Sunday | 77 | 0 | 0 | 77 | 35 |
| Fox Report | 1,679 | 0 | 0 | 1,679 | 0 |
| Hannity | 5 | 0 | 0 | 5 | 0 |
| The Journal Editorial Report | 52 | 0 | 0 | 52 | 18 |
| The O’Reilly Factor | 414 | 0 | 0 | 414 | 178 |
| Your World | 707 | 0 | 0 | 707 | 148 |
| **Total** | **7,281** | **603** | **447** | **6,678** | **1,524** |

Of the 603 additions, 463 previously had only processed words, 139 had no match and one had a weak caption cue. The 722 excerpts contain 792,392 whitespace-separated words. The 1,679 *Fox Report* gaps remain. There are no record numbers for that series in these two logs.

## Where the dialogue was

Fox published many interviews as ordinary stories. [Whose Budget Is It Anyway?](https://www.foxnews.com/story/whose-budget-is-it-anyway) appears under `/story/`. The publication date is February 2, 2004. The show notice gives January 30. We attribute the 999-word excerpt to that earlier date, which had no match in the previous review.

We searched for show names, hosts, dates and transcript notices and checked recurring series in the saved sitemap, including *Hot Stories*, *Ups and Downs* and *Trail Dust*. We excluded slugs already in the revised Fox index. We requested 784 distinct story URLs and retrieved 779. We used the [Fox notice parser](https://github.com/notnews/fox_news_transcripts/blob/299edb5/src/fox_news_transcripts/classify.py) to check the canonical URL, printed program and date, dialogue and publication lag. A selected page needs at least 100 words, four labeled turns and at least two distinct labels. Pages already covered, unresolved date conflicts and exact duplicate texts cannot add dates. The search is selective. Its yield cannot be extrapolated to all Fox stories.

The 722 selected excerpts have distinct text hashes. We compared their distinct five-word sequences to other new excerpts and the early reading collection. The largest overlap covered about 10% of a new excerpt's sequences. We set aside a later edit of the June 20, 2003 Condoleezza Rice interview and a near-duplicate October 22, 2007 panel before calculating this maximum. This can catch a duplicated page. It does not establish that all speech was new or that a program aired in the scheduled hour.

## How to check a date

The [page receipts](fox_early_pages.csv) retain the printed date, publication date, assigned date, rule and public URL for each part. Read `date` as a judgment about the episode. A blank `printed` means the parser could not extract a complete date. The first score uses the printed date, or the inferred date for a missing year or Saturday adjustment. The other score uses the strongest different date. For a correction the runner-up is the highest score outside the chosen alternative. A blank score means that comparison was unavailable.

* **Notice.** Use the dated program notice when publication follows within 30 days and the evidence does not conflict. If a *Special Report* notice names only the month and day, `month_day` requires a match in the seven days up to publication or on the day of publication.
* **Dialogue.** Following the earlier review, we reduce words to stems, keep terms in the NewsBank vocabulary and compare sets of three consecutive terms. We compare documents from the same show within seven days on either side of the notice and publication dates. Each date gets the score of its strongest document. A match requires at least 20 shared triples and at least five times the best score on another date. The [October 29, 2004 Jamie Rubin interview](https://www.foxnews.com/story/kerry-camp-reaction-to-ubl-tape) scored 149 versus 15. A weak match need not contradict a dated excerpt, since the archive may describe another part of the show.
* **Date corrections.** For `correct_day` and `correct_year` we require at least three dates to compare. The alternative must be within seven days or the same month and day one year away. It must precede publication by at most seven days or coincide with it, score at least 50 and beat every rival by a factor of five. [My Year in Iraq](https://www.foxnews.com/story/my-year-in-iraq) prints January 16, 2005. The page was published January 17, 2006. January 16, 2006 scored 145 against five for the strongest rival.
* **Provisional Saturdays.** In early 2004 a cluster of *Beltway Boys* pages prints a Thursday or Friday in 2003. The same month and day in 2004 falls on Saturday within 21 days of publication (`saturday_year`). [The February 28 discussion](https://www.foxnews.com/story/trail-dust-test-time-for-schwarzenegger) looks ahead to California’s [March 2, 2004 ballot](https://vigarchive.sos.ca.gov/2004/primary/propositions/prop57-title.html). For `headline_week`, we reviewed a conflict or malformed date against the named week. The [February 3–7 segment](https://www.foxnews.com/story/hot-stories-for-the-week-of-feb-3-7) prints January 25, 2003 but opens with [Bush’s February 6 speech](https://georgewbush-whitehouse.archives.gov/news/releases/2003/02/20030206-17.html). February 8 is a plausible Saturday. The speech rules out January 25 but cannot establish exact airtime.

Restricting the additions to dates with at least one strong match to the processed documents leaves 447 additions and 37,847 supported dates. This check favors programs and years present in both sources. A dated Fox interview can supply dialogue even when no matching commercial record is available. Excluding the two provisional Saturday rules instead leaves 592 additions.

## What remains recoverable

Two old acquisition logs identify 25,376 distinct NewsBank record numbers for Fox-labeled material. We extracted bibliographic fields only. We linked 11,951 records to 1,803 initially unresolved dates using the show and date, keeping weekend editions and unrelated series separate. The [restricted V3.5 release](https://doi.org/10.5281/zenodo.25598030) includes a retrieval list for 1,524 dates still open. Several numbers can describe the same interview. The list keeps all numbers and suggests the longest reported item first. We have not tested these numbers against a current subscription. A logged title or a processed word sequence earns no text credit.

**Where to start with NewsBank.** In `fox-early.zip`, `early/newsbank_targets.csv` has one row per open date with a lead. The 1,524 dates fall in 2003 (702), 2004 (515), 2005 (38) and 2007 (269). For longer passages, start with the first 101 rows. Each has an item with reported length of at least 4,000. That cutoff sets a search priority. Length alone cannot establish that an item covers an entire show.

The 9,878 record numbers suggest 7,310 initial lookups if we group identical nonblank titles of the same reported length within a program-date and keep untitled items separate. For example, the November 30, 2007 *Big Story* has two IDs for the same headline and length of 8,509. Keep both IDs until the text can be compared. The number of distinct interviews remains unknown.

### Why Fox Report needs another source

Of 1,679 open *Fox Report* dates, 1,367 precede the September 29, 2006 start of our UCLA Fox files. The rest concentrate on weekends. From that start through July 1, 2009, we compared the scheduled dates with every Fox program in two UCLA inventories.

| Eastern dates | Scheduled | Any Fox text in original files | Any Fox text in historical export | Fox Report supported | Still open |
|---|---:|---:|---:|---:|---:|
| Weekdays | 719 | 716 | 716 | 694 | 25 |
| Weekends | 288 | 32 | 125 | 1 | 287 |

The [historical export](https://github.com/notnews/lacc/tree/895970dd3e06c8aee0e47855b520cef8b5336603/coverage) counts transformed words. Of 125 weekend dates with text, 124 carry the label *The Half Hour News Hour*. None carry a *Fox Report* label. In the original files just three weekend recordings with text start in the 7 p.m. Eastern hour. October 21, 2007 is labeled as a Republican debate, May 31, 2008 as the Democratic delegate dispute and August 16, 2008 as *Fox Report*. Only the last contributes. The schedule assumes a daily program in this period. These gaps describe the available files and cannot establish whether a given edition aired.

To check both sources, extract `fox-early.zip` and `fox-inventory.zip` from V3.5. Run [the source check](early_sources.py) from the repository root with `python3 coverage/early_sources.py /path/to/early /path/to/inventory`. It reads the dated decisions, the two NewsBank indexes, `ucla_recordings.csv` and `lacc.csv`. The two UCLA columns overlap.

## Use the tables

`fox_early.csv` spans the same program-years as the original study. `scheduled`, `supported`, `updated` and `remaining` cover each entire program-year. Use `updated = supported + added`. `early_gaps`, `with_record`, `added`, `corroborated` and `with_record_open` refer only to gaps before July 2, 2009. The `with_record_open` column counts unresolved dates with at least one logged record number. To reproduce both tables, run `python3 coverage/early.py /path/to/recovery /path/to/early` from the repository root. Count show-date keys once even when several pages survive.

# CNN pages outside the 16-program calendar

[Page decisions](cnn_outside_pages.csv) · [Program codes by year](cnn_outside_codes.csv) · [Days missing from V7](cnn_outside_days.csv) · [Title corrections](cnn_outside_titles.csv) · [Calendar results](cnn_wayback.md)

**We retained 1,852 of 2,104 archived CNN pages, totaling 9,324,821 words.** Of those pages, 1,461 were absent from the original index and 391 had blank rows. They span 78 program codes and 1,151 dates. A page can be a short segment, a full hour or a repeat. The [published V7 files](https://doi.org/10.5281/zenodo.25556385) and the separate count of **37,641 of 39,391 scheduled program-dates** are unchanged.

| CNN website heading or series | Pages retained | Dates | Words | What changed |
|---|---:|---:|---:|---|
| News Stream | 421 | 421 | 2,756,238 | V7 has 51 pages coded `nwsm` in 2014. We recovered another 193, including [January 2](https://web.archive.org/web/20140820053703/http://transcripts.cnn.com/TRANSCRIPTS/1401/02/nwsm.01.html). |
| Moneyline | 344 | 344 | 2,841,731 | V7 has 24 pages coded `mlld` in 2002 and none in 2003. We retained another 226 and 111 respectively, including [January 2, 2003](https://web.archive.org/web/20031125174135/http://edition.cnn.com:80/TRANSCRIPTS/0301/02/mlld.00.html). The other seven are earlier Moneyline News Hour pages. |
| World Today | 112 | 89 | 87,923 | Several pages can describe a single date. |
| CNN Live Today | 97 | 9 | 68,998 | Counting pages as episodes would be particularly misleading here. |
| In The Money | 85 | 85 | 732,028 | We excluded [February 23, 2000](https://web.archive.org/web/20031224150856/http://www.cnn.com:80/TRANSCRIPTS/0002/23/itm.00.html). All 7,602 distinct five-word phrases already appear under `se.02` that day. |

These are website holdings across CNN services. A CNN URL alone cannot identify a domestic feed. Keep Moneyline separate from the Lou Dobbs Tonight calendar unless independent schedule evidence justifies linking them.

## Dates with no V7 text

Across January 1, 2000 through March 15, 2025, V7 contains no pages on 13 URL dates. This search retained 482 pages across all 13. The earlier calendar search had already recovered programs on eight of them. The other **five dates gained 205 pages**. On April 21, 2000 alone, we retained 36 pages, including [Inside Politics](https://web.archive.org/web/20011109082829/http://www.cnn.com:80/TRANSCRIPTS/0004/21/ip.00.html) and [Moneyline News Hour](https://web.archive.org/web/20011112075740/http://edition.cnn.com:80/TRANSCRIPTS/0004/21/mlld.00.html). This establishes that CNN published transcripts for those dates. It cannot establish full-day coverage or explain why V7 missed them.

The [CNN program label audit](cnn_labels.md) checks all 206 codes, identifies reused titles and shows how four program-date decisions affect coverage.

## Why the program label matters

The [October 8, 2014 archive](https://web.archive.org/web/20150525194101/http://transcripts.cnn.com/TRANSCRIPTS/1410/08/sgdi.01.html) calls the program *Somebody’s Gotta Do It*. V7 calls the same dialogue *The Van Jones Show*. The two texts have identical words in order after lowercasing and removing punctuation. Both contain 7,521 distinct sequences of five words.

We checked **all 71 V7 pages coded `vjs`**. All 31 from 2014–15 mention Rowe within the first 1,200 characters. Each has a matching `sgdi` page for the same date and segment with an identical sequence of lowercase alphanumeric tokens. The 31 V7 pages have only 16 distinct text hashes. The 40 from 2018–19 mention Van Jones in the opening and keep their title.

Apply [the title table](cnn_outside_titles.csv) by matching both `url` and `text_sha256` against V7. Use `program` only where `decision` is `correct_title` and preserve the original program, URL and code. Never replace every `vjs` title. We have evidence about labeling and repeated text. These comparisons cannot establish which broadcast was first.

## Which pages count?

We tried every [candidate](cnn_wayback_candidates.csv) on December 24, 2026 Pacific time. These were 1,645 unlisted keys and 459 previously blank rows from the [earlier index search](cnn_wayback.md). Of these, 2,073 have codes outside the 16 selected programs and 31 have a selected code outside its calendar dates. The earlier search covered legacy CNN paths and only 16 modern show paths. This sample cannot estimate omissions for the whole network.

* For each URL date, program code and **literal** segment number, we selected one replay. We tried other captures, mirrors and same-key redirects when needed. Changing only the explicit default port recovered five pages, including [Moneyline on May 7, 2002](https://web.archive.org/web/20040726171722/http://www.cnn.com/TRANSCRIPTS/0205/07/mlld.00.html). Two stray opening brackets in headlines hid dialogue from the parser. The `headline_repair` flag identifies these two cases.
* We required a program heading, a printed date agreeing with the URL, a readable clock and zone, and at least 100 words. An invalid time such as 08:90 stays unresolved. The [March 5, 2001 page](https://web.archive.org/web/20030803113300/http://edition.cnn.com:80/TRANSCRIPTS/0103/05/ltm.03.html) also prints July 8, 2003. Its discussion of Bush in Senegal fits the [presidential travel record](https://history.state.gov/departmenthistory/travels/president/bush-george-w) for the latter date. We credited neither date.
* We screened 327,612 V7 texts with the earlier corrections applied, 529 earlier recovery texts and the other archived pages. Exact normalized matches and sampled five-word sequences nominated pairs across dates and codes. For those pairs we compared actual sets of distinct five-word sequences. The denominator is the candidate page’s set. If a single comparison text contained at least 80%, we set that page aside. Within the batch we considered longer pages first and compared only with pages already retained.
* Of the 154 overlaps, 140 were assigned to V7, two to earlier recoveries and 12 to this batch. For example, [Moneyline segment 01](https://web.archive.org/web/20021103210421/http://www.cnn.com:80/TRANSCRIPTS/0206/04/mlld.01.html) shares all 8,267 phrases with [segment 00](https://web.archive.org/web/20021103210310/http://www.cnn.com:80/TRANSCRIPTS/0206/04/mlld.00.html). A repeated text does not prove a second airing.
* We held back 98 others. These include 41 with incomplete metadata, nine with unclear or conflicting dates including one overnight boundary, 22 non-airing notices, 11 blank bodies, nine unavailable captures, three non-transcript responses and three brief excerpts. The private Parquet preserves 2,059 nonempty texts after excluding notices. Select `decision == "retain"` for the reading collection.
* The [independent check](cnn_outside_checks.csv) compared all 10,630 within-day pairs of pages with at least ten words on the 13 empty dates. The search found all eight pairs sharing 80% or more of the smaller phrase set. This is a limited check. Partial matches, short passages and matches across dates can still escape detection.

## Reading and reproducing the results

In the page table, `date` is the URL date and `aired_date` comes from the printed heading. Keep leading zeros in `segment`. The `ref` column links to the selected replay. The original request used Wayback’s raw HTML modifier. The two hashes identify the HTML and parsed text. The `other_*` fields describe the strongest eligible comparison among retrieved pairs with at least 10% overlap relative to the smaller phrase set. A blank comparison means none was selected. Divide `shared` by `phrases` to get the fraction of the candidate matched. A page may have other matches.

Run `python3 coverage/cnn_outside.py` to rebuild both summaries from the public decisions and `python3 -m unittest discover -s coverage` to check them. The private supplement includes the text and public evidence. Original responses, checksums and collection scripts remain in the private research folder.

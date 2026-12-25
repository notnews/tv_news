# CNN transcripts recovered from the Wayback Machine

[Program-year counts](cnn_wayback_years.csv) · [All 1,761 open dates](cnn_wayback_gaps.csv) · [Page evidence](cnn_wayback_pages.csv) · [Previous review](cnn_handoffs.md) · [V7 release](https://doi.org/10.5281/zenodo.25556385)

**We found 83 CNN transcript pages covering 19 additional program-dates.** The combined research collection now has some text on **37,641 of 39,391** scheduled dates for 16 programs in 2000–2024. Eight documented preemptions and 1,742 open dates account for the rest. The original schedule and the published V7 files are unchanged.

| Program | Dates added | Pages | Words | Example |
|---|---:|---:|---:|---|
| Larry King Live | 9 | 9 | 77,695 | [June 25, 2003](https://web.archive.org/web/20040211134649/http://www.cnn.com:80/TRANSCRIPTS/0306/25/lkl.00.html). The first captures redirected to errors. A later snapshot preserved the interview. |
| American Morning | 4 | 68 | 56,721 | [January 8, 2002](https://web.archive.org/web/20030918224823/http://edition.cnn.com:80/TRANSCRIPTS/0201/08/ltm.01.html). Twenty segments count once. |
| Anderson Cooper 360 | 3 | 3 | 26,621 | [January 20, 2004](https://web.archive.org/web/20040122070439/http://www.cnn.com:80/TRANSCRIPTS/0401/20/acd.00.html), before the State of the Union. |
| Paula Zahn Now | 3 | 3 | 21,480 | [January 20, 2004](https://web.archive.org/web/20040122070721/http://www.cnn.com:80/TRANSCRIPTS/0401/20/pzn.00.html), including an interview with Wesley Clark. |

All 19 additions are from 2000–2005. **Twelve fall on eight days when V7 has zero pages across all CNN programs.** Four of those days have both King and American Morning. This pattern points to holes in the collection. It cannot identify the step that lost the pages. The [two January 20 King editions](cnn_handoffs.md) were already counted in the earlier review.

## How much more survives on dates we already counted?

We found 257 additional pages on 241 previously supported dates, including 222 with blank source rows. These are page counts. Some hours repeat, and captions can overlap the newly located website text.

* **Two mistaken notices.** On [July 3, 2023](https://web.archive.org/web/20230708014326/https://transcripts.cnn.com/show/cg/date/2023-07-03/segment/02) and [August 1, 2024](https://web.archive.org/web/20240803001110/https://transcripts.cnn.com/show/cg/date/2024-08-01/segment/02), archived 5 p.m. pages of The Lead contain 6,917 and 7,262 words. The earlier exports marked those segments as non-airings. Other segments already established both dates.
* **NewsBank corroboration.** On January 19–21, 2004, the archived Dobbs pages share 98.8% or more of their distinct five-word sequences with the CNNfn texts we had already accepted. For example, the [January 20 page](https://web.archive.org/web/20040122070555/http://www.cnn.com:80/TRANSCRIPTS/0401/20/ldt.00.html) shares 8,363 of 8,396 with NewsBank record 100398B336AA9886.
* **Likely repeat.** On August 18, 2009, the [10 p.m.](https://web.archive.org/web/20170613175557/http://www.cnn.com/TRANSCRIPTS/0908/18/acd.01.html) and [11 p.m.](https://web.archive.org/web/20170613092902/http://www.cnn.com/TRANSCRIPTS/0908/18/acd.02.html) AC360 pages share 7,256 of the later hour's 9,035 distinct phrases. That corroborates [the UCLA caption comparison](cnn_sources.md). Preserve both airings for exposure studies. Among the [621 within-date pairs](cnn_wayback_pairs.csv) across 20 program-dates in this search, only this pair shares over half of the smaller set. The selected sample cannot estimate how often CNN reruns programs.

## Three convincing-looking matches we left open

| CNN page | Why it receives no new credit |
|---|---|
| [CNN Tonight, April 28, 2014](https://web.archive.org/web/20150908223656/http://transcripts.cnn.com/TRANSCRIPTS/1404/28/cnnt.01.html) | The URL and heading agree on 2014. The Baltimore curfew transcript shares **8** phrases with the [2014 recording](https://archive.org/details/CNNW_20140429_020000_CNN_Special_Report) and **7,250** with the [2015 recording](https://archive.org/details/CNNW_20150429_020000_CNN_Tonight) at the same clock time. Preserve the printed date and flag a likely one-year error. [Comparison](cnn_airdate.csv). |
| [CNN Tonight, July 10, 2014](https://web.archive.org/web/20141013123713/http://edition.cnn.com/TRANSCRIPTS/1407/10/cnnt.01.html) | All 9,586 phrases appear on [July 9](https://transcripts.cnn.com/show/cnnt/date/2014-07-09/segment/01). The [July 10 recording](https://archive.org/details/CNNW_20140711_020000_The_Sixties) is labeled The Sixties. A duplicate page cannot establish a second airing. |
| [AC360, December 31, 2008](https://web.archive.org/web/20240929192647/https://transcripts.cnn.com/show/acd/date/2008-12-31/segment/03) | CNN labels the page AC360. Its opening note dates the half-hour to the midnight boundary and the dialogue begins with the New Year's countdown. We retain it as a special. |

## Search and decision rules

On December 24, 2026 Pacific time, we queried the [Internet Archive CDX index](https://github.com/internetarchive/wayback/blob/master/wayback-cdx-server/README.md) for 200 responses, collapsing captures by URL key. The [94 prefixes](cnn_wayback_index.csv) cover the old transcript paths for 2000–2025 on www, transcripts and edition, plus the 16 modern show paths. We matched by URL date through March 15, 2025, lowercased program code and literal segment number. We kept leading zeros, ignored host aliases and checked later snapshots when the first failed. A replay can fail even when indexed as a success.

The index returned 263,528 distinct in-scope page keys across those prefixes. Of these, 256,718 match V7 keys. Both earlier King pages were found independently. Among the remaining keys, we reviewed every missing or blank page on a scheduled, non-preempted program-date and sampled previously excluded non-airing notices.

| Page source | Checked | At least 100 words |
|---|---:|---:|
| Absent from original row index | 156 | 150 |
| Original row blank | 237 | 225 |
| Original notice | 30 | 2 |
| **Total** | **423** | **377** |

For each of 2,052 notice keys we used the largest stored size among the indexed captures returned for its hosts. We checked all ten of at least 4,000 bytes and 20 smaller controls selected by sorting the SHA-256 of date, show and segment. Both long transcripts were in the larger group. Stored size helps prioritize retrieval. The other 2,022 notices remain unverified.

Of the 1,761 previously open dates, 871 had no matching indexed URL and 848 had only screened notices. Of the 42 dates checked directly, 19 gained text, 20 yielded notices and three are the disputed cases above. None of the [five domestic NewsBank targets](cnn_domestic_requests.csv) had a matching archived page. Absence from this search cannot establish a cancellation.

## Reading the files

* [Page evidence](cnn_wayback_pages.csv) gives one selected replay per page. The decision categories partition all 423 pages. We retained 83 pages on newly supported dates and 257 additional pages on previously supported dates. Another 22 had substantial overlap with earlier recoveries, six closely matched same-day V7 pages, three matched neighboring dates, four had malformed times, one had the wrong year and one was the midnight special. The rest were 34 notices, 11 blanks and one failed replay.
* We compared distinct sequences of five lowercase alphanumeric tokens with the same show on the printed URL date and the day before and after. For open dates we also checked every same-day V7 program. The scores give the largest overlap with one corrected V7 page and one prior recovery. We flagged at least 80% overlap with V7 or 40% with prior recoveries, relative to the archived page. These review thresholds can miss partial overlap. Every credited page has a matching title, date, time and substantive dialogue.
* [Other candidates](cnn_wayback_candidates.csv) lists 2,104 missing or blank page keys outside the selected program-dates. The [follow-up](cnn_outside.md) checked every one. Those results remain separate from this calendar.
* Run `python3 coverage/cnn_wayback.py` to rebuild the [annual table](cnn_wayback_years.csv) from public decisions and `python3 -m unittest discover -s coverage` to test it. The earlier pilot gain is in `wayback`. This search adds `archive_added`. Both are included in `supported`. The private collection retains the HTML, parsed text, source checksums and retrieval code.

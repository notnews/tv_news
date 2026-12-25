# CNN pages filed under the wrong date

[Decisions](cnn_dating_decisions.csv) · [Review notes](cnn_dating_notes.csv) · [Earlier versions](cnn_dating_versions.csv) · [Reproduction](dating/BUILD.md)

**Three new dates have recording support. Another 15 are plausible from CNN's own reporting.** Use the first three for a conservative correction and examine the other 15 separately. None changes the 39,391-row [calendar comparison](cnn_dating_calendar.csv). We also recovered three earlier transcripts at URLs where the current page covers a different story. Preserve both versions.

## Recording evidence

Each number counts distinct five-word phrases shared by the current page and the recording. Times are Eastern. The last column gives the total number of distinct phrases in the page.

| CNN page and hour | Listed date | Match | Supported date | Match | Page |
|---|---|---:|---|---:|---:|
| [Newsroom, 9 a.m.](http://transcripts.cnn.com/show/cnr/date/2015-04-25/segment/01) | 2015-04-25 | 5 | [2016-04-25](https://archive.org/details/CNNW_20160425_130000_CNN_Newsroom_With_Carol_Costello) | 1,784 | 3,925 |
| [AC360, midnight](http://transcripts.cnn.com/show/acd/date/2017-01-15/segment/01) | 2017-01-15 | 1 | [2016-01-15](https://archive.org/details/CNNW_20160115_040000_Anderson_Cooper_360_Post_Debate_Special) | 3,827 | 10,645 |
| [New Year's coverage, 10 a.m.](http://transcripts.cnn.com/show/se/date/2020-01-01/segment/02) | 2020-01-01 | 7 | [2021-01-01](https://archive.org/details/CNNW_20210101_150000_CNN_Newsroom_With_Poppy_Harlow_and_Jim_Sciutto) | 3,186 | 6,311 |

The AC360 recording starts at 11 p.m. on January 14. The [preceding CNN page](http://transcripts.cnn.com/show/acd/date/2016-01-14/segment/02) ends in Gloria Borger's sentence about New York. The next page repeats part of that sentence and continues it. January 15 is the date of the segment. Treat it as part of the previous evening's special when counting episodes. The [earlier February 2016 AC360 correction](cnn_unmarked.md) served as a check and is excluded from these three.

Of 292 new [candidates](cnn_dating_pages.csv), 116 have [recording support](cnn_dating_recordings.csv) for the listed date, three favor another date and 173 lack a decisive recording comparison. The 15 [contextual judgments](cnn_dating_notes.csv) come from those 173. A blank judgment means we left the record alone. Archive footage for the US channel cannot generally settle a CNN International or HLN question. A story can also resurface on an anniversary. For example, the November 11, 2001 Larry King introduction explicitly looks back two months. Its 6,229 phrases shared with September 11 are a reason to keep the November date.

We used the strongest match among the retrieved recordings on each side. Support requires at least 300 shared phrases and 20% of the page. A correction also requires at least 2,500 phrases in the listed recording and no more than 100 shared phrases or 2% of the page, whichever is smaller. We checked [earlier starts](cnn_dating_lead.csv) up to two hours back when the target hour had no comparison. We compared whole recordings, which may span several hours. A recording match supports a date without establishing an exact start time.

## When one URL contains two stories

| Earlier copy and printed Eastern time | Earlier story | Current story and likely date | Earlier words | Phrases also in current text |
|---|---|---|---:|---:|
| [2003-11-28, 12:03](https://web.archive.org/web/20041223232944/http://transcripts.cnn.com:80/TRANSCRIPTS/0311/28/nfcnn.01.html) | Amanpour in Baghdad | Tsunami relief, 2004-12-28 | 934 | 1 of 916 |
| [2005-04-22, 15:00](https://web.archive.org/web/20050424085837/http://transcripts.cnn.com:80/TRANSCRIPTS/0504/22/lol.05.html) | Peter Pace nomination | Duke investigation, 2006-04-21 | 3,518 | 1 of 3,497 |
| [2006-08-14, 07:31](https://web.archive.org/web/20070611110906/http://transcripts.cnn.com/TRANSCRIPTS/0608/14/ltm.01.html) | Lebanon cease-fire | Karl Rove resignation, 2007-08-13 | 2,835 | 7 of 2,818 |

All three archived pages print the date in the URL and were saved before the likely date of the current story. Even combining all V7 pages on each listed day accounts for only 221, 936 and 878 of the earlier versions' phrases respectively. There is some repeated reporting. Keep the texts as distinct source versions, with no claim of three complete new episodes.

We compared the earliest indexed copy we could request for each of [275 URLs](cnn_dating_attempts.csv). **77 yielded usable text and 198 could not be retrieved.** Of the 77, [74 matched](cnn_dating_history.csv) on at least 90% of the smaller phrase set. All three recoveries came from the 43 readable pages in the initial group. The [broader search](cnn_dating_older.csv) returned 34 of 194 and added none. Retain the failures for a future retry. These selected pages give no population error rate.

## How we picked dates

We searched 327,612 V7 pages after the 404 text repairs. We used recurring four-word phrases and a separate comparison of headlines, excluding the target program code as a witness in both searches. Among [182 prior date conflicts](cnn_dating_validation.csv), the dialogue search ranked the supported alternative first in 100. Among the 74 where only the year changed, it found 47 and the headline search found 66. At least one found 70. This tests the rankings on known conflicts, before selection thresholds. Same-show copies are deliberately excluded as dating witnesses but appear in [full comparisons](cnn_dating_peers.csv).

[Neighboring days](cnn_dating_neighbors.csv) can overturn the year search. For example, the 2006 American Morning URL gives August 14. The anchor identifies Monday, August 13. The August 13, 2007 morning coverage shares 706 phrases, compared with 92 on August 14. The [review notes](cnn_dating_notes.csv) link the supporting CNN page. Two notes explicitly leave the date open.

Only five listed program-dates are in the schedule, all American Morning, each with at least eight transcripts before review. Every scheduled destination already has evidence. The count stays at **37,641 of 39,391** under the collection definition and **37,632** under the [earlier sensitivity check](cnn_unmarked.md). Neither count measures complete hours.

The [exporter](cnn_labels.py) preserves all prior fields. Join by URL and original text SHA-256. Use `dating_date_proposed` with `dating_basis` (recording or context), `dating_evidence` for the supporting link and `dating_version` for the separate archived text. The original fields remain unchanged. In the decisions file, `proposal` is the search result and `reviewed_date` is the date to consider for analysis. The December 25, 2026 Pacific snapshot keeps raw text in the restricted supplement.

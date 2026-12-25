# CNN program labels and repeated broadcasts

The [follow-up across all V7 pages](cnn_unmarked.md) adds evidence for unmarked copies, eight metadata fields and [three additional near-copy links](cnn_unmarked_alternatives.csv) for previously labeled pages. The original notice judgments below remain available.

[Findings by code](cnn_labels_summary.csv) · [Page decisions](cnn_labels_changes.csv) · [All code-year headings](cnn_labels_inventory.csv) · [Calendar judgments](cnn_labels_calendar.csv) · [Earlier recovery](cnn_wayback.md)

**Using a CNN page code as a program name can move thousands of pages into the wrong era.** All 327,612 [V7 pages](https://doi.org/10.5281/zenodo.25556385) were checked for title patterns and duplicate text. The file has 206 distinct nonempty codes and 392 incomplete routes without a code. We left those routes incomplete. The separate metadata table preserves every original heading, URL, date, time and text hash.

Of 14,498 pages flagged, 9,916 have supporting evidence specific to the page, 4,542 have only a plausible label from their code and period, and 40 need review. These numbers include the 31 [previous Van Jones corrections](cnn_outside_titles.csv). A marker can be a mention of another show. Treat the supported field as a research classification. It does not reconstruct the literal source heading or identify the presenter of every episode.

## The largest changes

| V7 field or code | Pages flagged | Evidence on the page or a matched source | Interpretation |
|---|---:|---:|---|
| Early Start with John Berman and Zoraida Sambolin | 7,611 | 6,218 | Use the shorter series name where supported. Four pages belong to New Day. One has a disputed year. |
| Don Lemon Tonight | 2,748 | 2,288 | These earlier pages fall in the CNN Tonight period, June 2014 to May 14, 2021. |
| Missing program | 2,612 | 43 | All are `aotc` pages in 2000. Only 43 unconflicted pages name Ahead of the Curve in the text windows. Leave other headings blank by default. |
| Hala Gorani Tonight | 569 | 513 | The World Right Now preceded the November 2017 launch. |
| CNN 10 | 471 | 454 | Student News preceded the January 2017 change. |
| Crime and Justice | 227 | 154 | The earlier 8 p.m. Banfield series was Primetime Justice. |
| The Global Brief | 82 | 80 | The earlier series was The Brief. |

The boundary between source exports matters. The [June 17, 2014](https://web.archive.org/web/20140819063120/http://transcripts.cnn.com/TRANSCRIPTS/1406/17/es.02.html) and [June 18](https://web.archive.org/web/20140819093152/http://transcripts.cnn.com/TRANSCRIPTS/1406/18/es.01.html) headings both say Early Start. V7 adds the two hosts on June 18, the first day in export 7 for this code. [Sambolin had already left](https://www.thewrap.com/cnns-zoraida-sambolin-exit-network/). None of the 7,611 later openings contains her first name in the first 1,200 characters. Seventeen matched legacy headings from June 18 onward give the short name. This pattern suggests retrospective labeling. We cannot tell which processing step produced it.

For CNN Tonight, compare [June 18, 2014](https://web.archive.org/web/20140819101051/http://transcripts.cnn.com/TRANSCRIPTS/1406/18/cnnt.01.html), [May 14, 2021](https://web.archive.org/web/20230307183122/http://www.cnn.com/TRANSCRIPTS/2105/14/cnnt.01.html) and [May 17](https://web.archive.org/web/20210629033822/http://transcripts.cnn.com/TRANSCRIPTS/2105/17/cnnt.01.html). The last page shows the [new title](https://www.newscaststudio.com/2021/05/18/don-lemon-tonight/). We kept the dates and code together when identifying episodes of the series.

The other boundaries have different evidence. [CNN announced the Gorani switch](https://cnnpressroom.blogs.cnn.com/2017/11/03/hala-gorani-tonight-debuts-on-cnn-international/) and the November 6 opening introduces the debut even though [the archived heading lags](https://web.archive.org/web/20190112160715/http://transcripts.cnn.com:80/TRANSCRIPTS/1711/06/wrn.01.html). Compare [Student News on December 16](https://web.archive.org/web/20161218165944/http://transcripts.cnn.com:80/TRANSCRIPTS/1612/16/sn.01.html) with [CNN 10 on January 5](https://web.archive.org/web/20170107195415/http://transcripts.cnn.com:80/TRANSCRIPTS/1701/05/sn.01.html). [The Brief in 2019](https://web.archive.org/web/20191027050901/http://transcripts.cnn.com/TRANSCRIPTS/1910/10/bbn.01.html) predates [the October 2021 launch](https://cnnpressroom.blogs.cnn.com/2021/10/25/the-global-brief-with-bianca-nobilo-returns-to-cnn-internationals-emea-prime-time-lineup/). For Banfield, we stopped at November 30, 2017. The time shifts on December 4 and the next day's handoff names Crime and Justice. A [February 2018 heading](https://web.archive.org/web/20180706032141/http://transcripts.cnn.com:80/TRANSCRIPTS/1802/20/ptab.01.html) still says Primetime Justice while the host identifies Crime and Justice.

## Does the coverage conclusion change?

The [calendar](cnn_wayback_years.csv) still has 39,391 expected program-dates and 37,641 supported by the earlier collection rule. We checked 58 dates where **every** V7 page also had a copy under a different code, plus Thanksgiving 2015 after the Newsroom introduction raised a question. A different code can be an alias. All 59 judgments are in the [review table](cnn_labels_calendar.csv).

We retained 49 dates, identified three repeats and separated three specials. Four dates had strong evidence of other programming across every credited page. Removing just those four leaves **37,637** dates with program evidence. Also setting aside all three ambiguous specials leaves **37,634**. Both are sensitivity checks. The schedule and previous counts are unchanged. The four dates account for six pages.

| Expected | Recording and dialogue evidence | Shared five-word phrases by page |
|---|---|---:|
| The Lead, November 26, 2015 | [CNN Newsroom](https://archive.org/details/CNNW_20151126_210000_CNN_Newsroom). Keilar introduces Newsroom. | 3,212 and 2,052 |
| OutFront, March 1, 2016 | [Super Tuesday 1](https://archive.org/details/CNNW_20160302_000000_Americas_Choice_2016_Super_Tuesday_1). Blitzer opens election coverage. | 5,409 |
| OutFront, March 8, 2016 | [Super Tuesday 2](https://archive.org/details/CNNW_20160309_000000_Americas_Choice_2016_Super_Tuesday_2). Cooper opens election coverage. | 5,498 |
| Early Start, September 15, 2021 | [New Day](https://archive.org/details/CNNW_20210915_090000_New_Day_With_John_Berman_and_Brianna_Keilar). Both pages also match New Day segments 07 and 08. | 2,761 and 1,601 |

Other apparent conflicts are informative. The [February 13, 2017 Early Start recording](https://archive.org/details/CNNW_20170213_090000_Early_Start_With_John_Berman_and_Christine_Romans) shares 980 phrases with the page labeled 4 p.m. The [4 p.m. recording](https://archive.org/details/CNNW_20170213_210000_The_Lead_With_Jake_Tapper) shares ten. We propose 4 a.m. Eastern. An Early Start page dated December 3, 2016 shares 4,769 of 4,794 phrases with New Day a year earlier and eight with the 2016 recording. We could not confirm the earlier recording and left the year unresolved. See the [caption comparisons](cnn_labels_recordings.csv).

## Reading the evidence

* [Archived pages](cnn_labels_archive.csv) cover 407 targeted checks across 176 codes. Of these, 385 agree on the printed date and first 100 normalized words, or the available opening if shorter with at least 25 words. Two of the 385 have blank headings. We sampled indexed legacy pages by code, title and year, emphasizing changes and the export boundary. This cannot estimate a population error rate.
* [Page decisions](cnn_labels_changes.csv) use URL and original text SHA-256 together. The evidence field `basis` distinguishes a matched archival heading, named marker, reviewed opening, recording, equal text or identical normalized tokens. Markers come from the first 1,200 or last 400 characters, combined with a code and period rule. A marker alone can mislead. For example, we used [the archived Lisa Ling title](https://web.archive.org/web/20150525150955/http://transcripts.cnn.com/TRANSCRIPTS/1411/16/tlll.01.html) and her name in the openings. We withheld ten that also had a different code. Two mixed programs stay in review.
* [Exact copies](cnn_labels_duplicates.csv) list 1,379 pages in 614 groups with identical SHA-256 under different codes, including missing codes. Each row points to one other code. [Similar copies](cnn_labels_similar.csv) list both directions. We screened different hashes sharing words 43–70 of an opening of at least 90 tokens, skipping groups larger than 40, plus targeted New Day comparisons. A pair needs at least 100 common distinct five-word sequences and 90% of the larger set. Changed openings and short clips can escape this test.
* [Repeat notices](cnn_labels_encores.csv) flag 1,302 subheadings starting with Encore or Rebroadcast. For 507 we found an earlier URL date with byte-identical dialogue. A notice may describe only one part of a broadcast. The [repeat review](cnn_repeats.md) traces 748 of the other 795 to earlier material and explains why 47 remain separate. A later page can represent another exposure even when the dialogue is identical.

Run `python3 coverage/cnn_labels.py` to rebuild the summary and `python3 -m unittest discover -s coverage` for the checks. With PyArrow installed, run `python3 coverage/cnn_labels.py --attach /path/to/cnn-transcripts.parquet /path/to/new-metadata.parquet` using the original V7 file. The result contains the original seven identifying fields, evidence flags and three repeat fields. Use `repeat_decision` to distinguish copies from edits, `repeat_copy_of` for likely copies and `repeat_recording` for the caption supplement. A blank decision means the page was outside this notice review. Use `program_supported` where populated and otherwise retain `program`. Keep `program_candidate` for sensitivity checks. It includes period estimates and disputed rows. The proposed clock is separate. All original text stays in V7.

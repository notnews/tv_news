# CNN recovery across 16 programs

[Latest counts](cnn_handoffs.md) · [Historical review](cnn_history.md) · [Counts by program and year](cnn_sources.csv) · [Recording and document decisions](cnn_source_review.csv) · [Open dates](cnn_open.csv) · [First review](cnn_v7.md) · [Restricted V7 release](https://doi.org/10.5281/zenodo.25556385)

**37,616 of 39,391 scheduled program-dates have some text, about 95%.** The V7 website collection accounts for 37,485 dates. The first review added 70 and this search added 61. The schedule is unchanged. The additions are a separate research collection. V7 itself has not changed.

A program-date counts once even when we have several hours, a shorter excerpt or a likely repeat. The estimate describes access to text for the named program. It cannot tell us how much of an episode survives or how many unique episodes we have.

## Where the search paid off

| Source | Dates added | Evidence |
|---|---:|---|
| Internet Archive | 51 | 61 caption files. About half the overall gain came from 30 dates for *At This Hour*. |
| UCLA / LACC | 9 | 13 caption files, including eight recordings across five shows on August 18, 2009. |
| Licensed transcript review | 1 | *OutFront* on September 3, 2015. |
| NewsBank and Vanderbilt | 0 | The available NewsBank sample duplicated website text. Vanderbilt often describes a different show. |

On [February 23, 2015](https://transcripts.cnn.com/show/cnr/date/2015-02-23/segment/04), Carol Costello introduces *At This Hour*. The [11 a.m. recording](https://archive.org/details/CNNW_20150223_160000_At_This_Hour_With_Berman_and_Bolduan) names Berman and Bolduan and has 8,573 caption words. The best same-day website page shares only 133 of its 8,645 distinct five-word sequences. We kept the captions. On March 3 the archive has the same show label, but the [recording](https://archive.org/details/CNNW_20150303_160000_At_This_Hour_With_Berman_and_Bolduan) covers Netanyahu addressing Congress. We left that date open.

On September 3, 2015, [The Situation Room](https://transcripts.cnn.com/show/sitroom/date/2015-09-03/segment/02) hands off to *OutFront*. Document 172 in the 2015 OutFront file opens with Pamela Brown at 7 p.m. Both reference the same 10 p.m. film. We accepted that document. A different document dated April 28, 2014 describes the [Baltimore curfew of April 2015](https://www.cbsnews.com/baltimore/news/details-of-baltimore-emergency-curfew/). We left the date uncorrected and excluded it.

**Repeat risk varies by program.** [Compare hours on the same date](cnn_pairs.csv). On August 18, 2009 the 10 and 11 p.m. AC360 recordings share 5,020 of the earlier hour's 7,100 distinct phrases. Pairs of *Situation Room* hours share only 92 to 197. The later AC360 hour probably reuses substantial material. Preserve both records and avoid counting them as two independent episodes. A single shared segment or commercial can also raise overlap.

## What remains

The first review identified eight explicit preemptions. A further **1,767 dates remain open**. The [worklist](cnn_open.csv) splits those dates into five mutually exclusive groups. Context helps set priorities. None of these groups adds named-program text or proves a cancellation.

| Review | Dates | What we know |
|---|---:|---|
| `midday` | 335 | An 11 a.m. page under CNN Newsroom or special coverage has at least 500 words on an *At This Hour* gap date. |
| `friday_both` | 44 | Recordings starting in both the 9 and 10 p.m. hours match other CNN pages on a *CNN Tonight* Friday. |
| `other_page` | 126 | A recording labeled for the expected show matches a page under another code. The code alone cannot identify the episode. |
| `notice` | 558 | The expected code has a notice and none of the three signals above. |
| `absent` | 704 | No expected page or signal above. Look here first for historical transcripts. |

**Start with historical indexes.** Of the 704, 284 precede 2010, including 100 *Paula Zahn Now*, 76 *Larry King Live* and 52 AC360 dates. A dated source index for those shows could narrow the search before acquiring text. Holidays, schedule changes and specials may still explain some of these gaps.

**The midday run is systematic.** The [11 a.m. comparison](cnn_midday.csv) covers all 368 open *At This Hour* dates from the first review. From March 25, 2020 through April 16, 2021, all 276 weekdays have an alternative CNN page. Stanford's recording index lists *CNN Newsroom* on 239. [CNN's February 2021 lineup](https://cnnpressroom.blogs.cnn.com/2021/02/17/cnn-announces-new-morning-and-dayside-lineup/) still identifies *At This Hour* at 11. Even the [April 13, 2020 recording label](https://archive.org/details/CNNW_20200413_150000_At_This_Hour_With_Kate_Bolduan) conflicts with [CNN's handoff to John King](https://transcripts.cnn.com/show/cnr/date/2020-04-13/segment/05). We keep the calendar and flag the discrepancy. The 30 caption recoveries and these 335 dates leave just three without either signal.

**Friday evidence is selective.** Of 90 [Friday dates with other recording labels](cnn_tonight.csv), 71 have at least one strong match, 44 in both hours. On May 30, 2014 those include [The Sixties](https://transcripts.cnn.com/TRANSCRIPTS/1405/30/tsix.01.html) and [CNN Spotlight](https://transcripts.cnn.com/TRANSCRIPTS/1405/30/cspo.01.html). Even two matches can leave part of the evening unaccounted for.

## Source limits

* **[NewsBank](cnn_newsbank.csv).** The U.S. export in this pass covers December 1–2, 2011. The [later historical review](cnn_history.md) covers three additional exports. Of 250 records, 206 were wire stories, 12 CNN International and 32 labeled CNN. Fourteen documents mapped to nine scheduled program-dates across five shows. Every distinct five-word sequence in each of those documents also occurs in its best same-day CNN page. The reference is the one-based row within this export. All ten scheduled dates already had website text. This sample says little about the full NewsBank collection.
* **[Vanderbilt](cnn_vanderbilt.csv).** The historical export contains 112,034 CNN Evening News segment records on 5,682 dates in 2000–19. Only 50,104 have nonempty abstracts after removing four common placeholder patterns. They are descriptions. For 2020–24, we compared 1,617 dates with at least 150 excerpt words. Of 624 strong matches, 623 carry the calendar title *Anderson Cooper 360*. Of those, 385 match *CNN Newsroom*, 132 *The Situation Room*, 98 AC360 and eight other pages. On [November 29, 2024](https://transcripts.cnn.com/show/sitroom/date/2024-11-29/segment/02), *The Situation Room* shared 1,169 phrases versus 94 for the runner-up and three for another week. Of 50 excerpt dates with unresolved AC360 coverage, none yielded a strong match to an AC360 page. That last result is partly mechanical because we selected dates already lacking that page. [Export and calendar limits](vanderbilt.md) apply throughout.
* **Captions.** We checked 114 UCLA members selected by title on open dates in the 2006–12 inventories, 232 title-based Archive leads from Stanford and the Archive, and 186 Friday alternatives. Fourteen UCLA files had no words. Eight midnight starts were set aside because they could belong to the previous evening. Two Archive requests failed on November 10, 2022. This is a targeted search. Captions can include advertisements, adjacent programs and transcription errors.

## Audit and reproduction

In [the decision table](cnn_source_review.csv), `ia` and `friday` references are Archive identifiers, `ucla` references are source paths and `drive` references identify the two outstanding documents from the earlier licensed review. Times are Eastern. A file earns `text` after review of the dialogue, host identification, adjoining hours or handoff. Reasons are sometimes shared across several hours on one date. Word counts include all material in the file.

Using [the dialogue comparison code](cnn_dialogue.py), we compared each recording’s distinct five-word sequences against all V7 pages that date, using the [text repairs](cnn_repairs.csv). Lowercase and split into runs of English letters or digits. The `shared` and `second` counts are the best and next best intersections. The control is the maximum against pages seven days earlier. A strong match requires at least 100 phrases and 20% of the recording's phrases, a runner-up below that threshold and more than five times the control. This conservative rule misses split pages and repeats. A matching page can itself be a rerun from a different hour.

Vanderbilt excerpts are shorter. Require at least 80 phrases and 15%, a runner-up below that threshold, and at least five times the overlap of another week's excerpt with the winning page. Choose the first available same weekday one to four weeks before, then one or two weeks after. Requiring five times the runner-up too leaves 602 matches, of which 371 match Newsroom and 93 AC360. The main conclusion survives.

Rebuild the program-year counts from the published decisions with `python3 coverage/cnn_sources.py`. Run `python3 -m unittest discover -s coverage` from the repository root. Accepted text takes precedence, then midday evidence, both Friday hours and other page matches. The `remaining` column combines notices and absent dates without these signals. To repeat the dialogue checks one needs the source material. This repository publishes counts, identifiers and judgments only.

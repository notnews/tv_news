# Historical CNN transcripts in NewsBank

[Latest counts](cnn_wayback.md) · [Follow-up](cnn_handoffs.md) · [Counts after NewsBank](cnn_history_years.csv) · [284 dated decisions](cnn_history.csv) · [Export inventory](cnn_newsbank_inventory.csv) · [CNNfn comparison](cnn_dobbs.csv) · [Prior review](cnn_sources.md)

**Five missing editions of Lou Dobbs Tonight survive in the CNNfn export.** All five introductions identify the program, weekday and date. This brings the combined research collection to **37,621 of 39,391 scheduled program-dates** with some text. Eight documented preemptions and 1,762 open dates account for the rest. The [V7 release](https://doi.org/10.5281/zenodo.25556385) and the schedule are unchanged.

| Date | NewsBank record | Words | What identifies the broadcast |
|---|---|---:|---|
| 2003-11-25 | 0FF123E5F0E33FCD | 8,026 | Medicare legislation. [CNN also previews Dobbs later that night](https://transcripts.cnn.com/TRANSCRIPTS/0311/25/asb.00.html). |
| 2004-01-19 | 100344511E76B9CE | 8,434 | Iowa caucuses. Dobbs hands off to Blitzer and Woodruff. |
| 2004-01-20 | 100398B336AA9886 | 8,396 | Preview of [Bush's State of the Union address](https://transcripts.cnn.com/TRANSCRIPTS/0401/20/se.05.html). |
| 2004-01-21 | 1003ED0EE6E5464B | 8,397 | Bush in Arizona following the address. Dobbs hands off to Cooper. |
| 2004-06-30 | 1038FA113B24D7A8 | 8,406 | Transfer of Hussein's legal custody. [Blitzer introduces the show](https://transcripts.cnn.com/TRANSCRIPTS/0406/30/wbr.00.html). |

These are dated program texts. The CNNfn label leaves the precise CNN airing time uncertain. Word counts include boilerplate and any trailing material.

## Why use a financial channel's transcripts?

The export contains 351 Dobbs documents on 282 dates. For 277 dates we also have CNN's own Dobbs page. **Every one of the 277 has a close match.** Of 346 documents on those dates, 345 share at least 97% of their distinct five-word sequences with the same-day CNN text and beat the closest comparison date. The median overlap is about 99.5% on the same date and 1.6% on comparison dates.

The exception is informative. Record 0FEC86CB60B04556 is filed on November 12, 2003 but announces Tuesday, November 11. It shares 7,973 phrases with [November 11](https://transcripts.cnn.com/TRANSCRIPTS/0311/11/ldt.00.html) and only 103 with [November 12](https://transcripts.cnn.com/TRANSCRIPTS/0311/12/ldt.00.html). A second record matches November 12. Christmas 2003 and New Year's Day 2004 also share much of a special. Count distinct dates and retain the document identifiers.

In [the comparison](cnn_dobbs.csv), each row is one CNNfn record. We used [the same tokenizer](cnn_dialogue.py) and the repaired V7 pages. Divide each overlap count by `phrases`. The `same` field gives the largest intersection with a same-day Dobbs page. The `control` field takes the largest intersection with available Dobbs pages one or seven days before or after. For the five missing dates, `best_other` compares all other CNN pages that day. None reaches 8% overlap. We reviewed the spoken dates and content before crediting any of the five.

## What the catalogs and files establish

The starting set was the 284 pre-2010 dates marked `absent` in the [earlier worklist](cnn_open.csv). The [2021 Access World News Research Collection catalog](https://www2.utp.edu.co/cms-utp/data/bin/UTP/web/uploads/media/biblioteca/archivos/Periodicos_Newsbank_2020.pdf#page=130) lists six relevant programs. We used the indexed title entries because the university PDF download timed out. The page references in [the backfile table](cnn_backfiles.csv) identify each entry.

| Program | Listed start | Original gaps | On or after start | Recovered |
|---|---|---:|---:|---:|
| [Paula Zahn Now](https://www2.utp.edu.co/cms-utp/data/bin/UTP/web/uploads/media/biblioteca/archivos/Periodicos_Newsbank_2020.pdf#page=154) | 2003-09-08 | 100 | 100 | 0 |
| [Anderson Cooper 360](https://www2.utp.edu.co/cms-utp/data/bin/UTP/web/uploads/media/biblioteca/archivos/Periodicos_Newsbank_2020.pdf#page=130) | 2003-09-08 | 52 | 52 | 0 |
| [Larry King Live](https://www2.utp.edu.co/cms-utp/data/bin/UTP/web/uploads/media/biblioteca/archivos/Periodicos_Newsbank_2020.pdf#page=148) | 2003-04-04 | 76 | 46 | 0 |
| [Lou Dobbs Tonight](https://www2.utp.edu.co/cms-utp/data/bin/UTP/web/uploads/media/biblioteca/archivos/Periodicos_Newsbank_2020.pdf#page=149) | 2003-06-16 | 45 | 45 | 5 |
| [The Situation Room](https://www2.utp.edu.co/cms-utp/data/bin/UTP/web/uploads/media/biblioteca/archivos/Periodicos_Newsbank_2020.pdf#page=159) | 2005-08-08 | 4 | 4 | 0 |
| [American Morning](https://www2.utp.edu.co/cms-utp/data/bin/UTP/web/uploads/media/biblioteca/archivos/Periodicos_Newsbank_2020.pdf#page=130) | 2003-03-14 | 7 | 1 | 0 |

A start date establishes a search window only. The [public Access World News title list](https://titlelist.newsbank.com/View?list=Access+World+News) retrieved December 24, 2026 contained 7,106 titles, three tagged CNN and no start dates. None of the six appears there. The editions and products can differ. Current institutional access and individual holdings remain unverified. [Access Broadcast Transcripts](https://library.seu.edu/access-broadcast-transcripts-newsbank) is a library search route that includes CNN.

We checked three archived exports, each last modified in July 2014. They contain 18,315 CNNfn file rows, 17,285 CNN International file rows and 47,246 CNN Wire file rows. Filtering the source label, including FDCH variants, leaves 18,230, 14,269 and 44,869 respectively. The [inventory](cnn_newsbank_inventory.csv) counts exact program titles across those rows and distinct dates before 2010. International and Wire had no exact title and date matches to the 284 gaps. One International special on July 18, 2007 features Zahn but shares 8,357 of 8,381 phrases with [CNN's existing debate countdown](https://transcripts.cnn.com/TRANSCRIPTS/0707/18/se.01.html). The [handoff](https://transcripts.cnn.com/TRANSCRIPTS/0707/18/sitroom.03.html) also identifies the countdown.

## How we selected the 11 follow-up searches

The [follow-up review](cnn_handoffs.md) narrows this list to [five searches](cnn_domestic_requests.csv). We started with the [11 title and date requests](cnn_newsbank_requests.csv) marked `handoff` in the [dated decisions](cnn_history.csv). These **11 dates** have an explicit introduction from an adjacent CNN program, including [Paula Zahn Now on January 29, 2004](https://transcripts.cnn.com/TRANSCRIPTS/0401/29/acd.00.html). Request the U.S. CNN result list with program, publication date, broadcast time and zone if present, headline, record number and word count. Check the nearest day too. A handoff supports a search and earns no text credit.

Of 248 dates on or after the listed starts, 243 still lack accepted text. They include the 11 handoffs, 215 ordinary lookups, ten dates with evidence of other programming and seven likely overnight shifts. Of 36 earlier dates, 35 fall in `before_start` and one has overnight evidence. These judgments are selective. Only `recovered` changes the coverage count.

* **Overnight.** All eight Larry King cases have a related edition after midnight and a separate 9 p.m. show later that calendar day. For example, [Iowa caucus coverage](https://transcripts.cnn.com/TRANSCRIPTS/0801/03/se.04.html) hands off to [King just after midnight](https://transcripts.cnn.com/TRANSCRIPTS/0801/04/lkl.01.html), followed by a [different evening interview](https://transcripts.cnn.com/TRANSCRIPTS/0801/04/lkl.02.html). We retain the calendar dates and flag likely shifts for episode research. The January 2000 handoff announces midnight while the next page says 1 a.m.
* **Other programming.** One extended AC360 broadcast, four election-night slots on November 2, 2004 and five July 2007 debate previews provide reasons to deprioritize those dates. They remain open.

Run `python3 coverage/cnn_history.py` to regenerate the counts and `python3 -m unittest discover -s coverage` to check the evidence. The underlying exports and newly recovered dialogue are kept separately under restricted access.

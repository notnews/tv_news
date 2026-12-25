# CNN transcript coverage across 16 programs

[Latest counts](cnn_handoffs.md) · [Source comparison](cnn_sources.md) · [Program-year counts](cnn_v7.csv) · [Dated decisions](cnn_review.csv) · [Text repairs](cnn_repairs.csv) · [V7 on Zenodo](https://doi.org/10.5281/zenodo.25556385) · [Earlier evening study](cnn.md)

**The V7 calendar has 39,391 scheduled program-dates. The release marks 37,485 as represented. The review adds text for 70 dates and identifies eight preemptions.** This brings the number with some text to 37,555, about 95%. The denominator stays fixed. A date can have several pages, a partial interview or a repeat. These figures cannot establish full episodes or hours of coverage.

The V7 website file spans January 2000 through March 15, 2025. Each series has its own schedule through 2024 or earlier. We regenerated the expected weekdays and Sundays from the two period files in the release, then counted pages by URL date and program code. The page counts agree on all 39,391 dates and sum to 86,683 pages. This checks implementation. The underlying schedule assumptions still matter, particularly Friday hours for CNN Tonight.

| Program | Scheduled | V7 | Added | With text |
|---|---:|---:|---:|---:|
| Anderson Cooper 360 (`acd`) | 5,562 | 5,235 | 19 | 5,254 |
| At This Hour (`ath`) | 2,385 | 2,017 | 0 | 2,017 |
| The Lead (`cg`) | 3,077 | 2,995 | 5 | 3,000 |
| CNN Tonight and Don Lemon Tonight (`cnnt`) | 2,475 | 2,118 | 22 | 2,140 |
| Erin Burnett OutFront (`ebo`) | 3,457 | 3,297 | 14 | 3,311 |
| Early Start (`es`) | 3,170 | 3,048 | 1 | 3,049 |
| Fareed Zakaria GPS (`fzgps`) | 866 | 825 | 0 | 825 |
| Lou Dobbs Tonight (`ldt`) | 1,673 | 1,625 | 0 | 1,625 |
| Larry King Live (`lkl`) | 2,859 | 2,762 | 0 | 2,762 |
| American Morning (`ltm`) | 2,605 | 2,589 | 6 | 2,595 |
| New Day (`nday`) | 2,446 | 2,437 | 2 | 2,439 |
| Piers Morgan Tonight / Live (`pmt`) | 835 | 778 | 0 | 778 |
| Paula Zahn Now (`pzn`) | 1,019 | 916 | 0 | 916 |
| Reliable Sources (`rs`) | 660 | 641 | 0 | 641 |
| The Situation Room (`sitroom`) | 5,062 | 4,966 | 1 | 4,967 |
| Wolf (`wolf`) | 1,240 | 1,236 | 0 | 1,236 |

## What changes the count

* **42 dates under other CNN codes.** We searched the first 1,500 characters of same-date pages for references to missing programs, then reviewed openings, handoffs and caption matches. We accepted introductions of the program, including named special editions. Guest credits, clips, previews and mentions like “on CNN tonight” are insufficient. Each decision links one example. The study treats Don Lemon Tonight and CNN Tonight as one series and accepts shifted hours. This includes several Friday broadcasts at 9 p.m. in 2022. Distinct dates can have the same content. On [December 24](https://transcripts.cnn.com/show/se/date/2012-12-24/segment/02), [25](https://transcripts.cnn.com/show/se/date/2012-12-25/segment/02) and [31](https://transcripts.cnn.com/show/se/date/2012-12-31/segment/09), 2012, the AC360 retrospective has the same 6,589 distinct five-word sequences after lowercasing and tokenizing letters and digits. Count three dated pages and provisionally one episode. December 25 was a 2 p.m. showing.
* **10 dates from the 2015 supplement.** These [V6](https://doi.org/10.5281/zenodo.25476484) matches use separate documents. We reproduced the ten counts of shared five-word sequences against the saved recordings. V7 includes the restored March 14, 2019 OutFront page, so it earns no further credit here. Across the original 9,845 evening dates, V7 alone has 9,071 and the V6 comparison including the ten has 9,081.
* **18 additional dates with captions.** We re-parsed 76 saved Internet Archive pages corresponding to 74 evening dates. All matched the saved text fingerprints. These 18 have explicit program cues and no accepted page or supplement in this review. For example, the [August 18, 2017 AC360 recording](https://archive.org/details/CNNW_20170819_000000_Anderson_Cooper_360) introduces John Berman filling in for Cooper and has 7,279 caption words. The [CNN page](https://transcripts.cnn.com/show/acd/date/2017-08-18/segment/01) still had an empty body. Captions can contain ads, transcription errors and adjoining programs.
* **Eight preemptions.** An explicit replacement or return announcement explains the gap. For instance [CNN Newsroom on July 20, 2014](https://transcripts.cnn.com/show/cnr/date/2014-07-20/segment/01) says that coverage of Flight 17 displaced Reliable Sources. We give no text credit for the displaced show.

The search was selective. The 42 assignments reuse V7 pages. Join them by date, code and segment to avoid counting those pages twice in the full corpus. Broadcast evidence is much richer for the three evening programs. There are 1,836 dates without accepted text, including the eight documented preemptions. Of the remaining 1,828, 899 have an unadjudicated notice and 929 lack one. These are leads for review. Treating them all as lost transcripts would overstate the opportunity.

## Why a notice can mislead

Of 928 dates classified as notice-only under the expected code, **28 have text elsewhere**. On December 21, 2022 CNN carried President Zelenskyy’s address. The [OutFront notice](https://transcripts.cnn.com/show/ebo/date/2022-12-21/segment/01) coexists with a named [7 p.m. special edition](https://transcripts.cnn.com/show/se/date/2022-12-21/segment/02). We found 6,268 matching five-word sequences in the [recording](https://archive.org/details/CNNW_20221222_000000_Erin_Burnett_OutFront), versus 184 for the next closest CNN page that day. CNN also identifies [The Situation Room at 6](https://transcripts.cnn.com/show/se/date/2022-12-21/segment/01) and [AC360 at 8](https://transcripts.cnn.com/show/se/date/2022-12-21/segment/03). A different question, such as whether the usual episode aired at its usual time, requires a separate judgment.

## Where to check the schedule

[The 198 CNN Tonight dates still open without a notice](cnn_tonight.csv) include 94 Fridays. Fridays account for 495 of the 2,475 scheduled dates. That puts 94 gaps on 495 Fridays (19%) and 104 on 1,980 other weekdays (5%). This comparison uses the full weekday calendar, including dates with notices.

On 90 of those 94 Fridays the recording inventory lists other titles in the expected hours. On May 30, 2014, for example, the recordings start with [The Sixties](https://archive.org/details/CNNW_20140531_010000_The_Sixties), [CNN Spotlight](https://archive.org/details/CNNW_20140531_020000_CNN_Spotlight) and [Unguarded](https://archive.org/details/CNNW_20140531_023000_Unguarded_With_Rachel_Nichols). Check dated Friday schedules before searching for more transcripts. The four matching starts and the 25 dates with only an overnight title match are reasons to keep the Friday rule open for review. A title alone cannot establish a preemption or a repeat.

## What changes the words

The [patch index](cnn_repairs.csv) covers the entire 327,612-page V7 file. It leaves program-date keys unchanged.

* **403 pages contain two identical halves.** Require at least 200 whitespace-separated words and exact equality of the two word sequences, including case and punctuation. Keep the first half with its original line breaks. This removes 1,862,643 repeated words. Of the 654 pages sourced from `cnn-segments.jsonl`, 376 pass this screen. The [January 14, 2019 AC360 row](https://transcripts.cnn.com/show/acd/date/2019-01-14/segment/01) goes from 17,758 to 8,879 words. This rule never merges pages or airings. It can miss near duplicates or shorten an intentional exact repetition.
* **One page had only an editor’s note.** We rechecked all 27 covered dates totaling fewer than 3,000 words and four unfilled blank dates on December 24, 2026. Of the 32 pages, three contained two copies of the body. Only [Larry King on November 25, 2003](https://transcripts.cnn.com/show/lkl/date/2003-11-25/segment/00) supplied substantial new dialogue. Its V7 body has nine words. The current page yielded 17,118 words in two identical halves. We kept 8,559, including the note. The date was already counted. One blank [Situation Room page](https://transcripts.cnn.com/show/sitroom/date/2018-11-06/segment/01) now reports election coverage instead.

## Reproduce

From the project root, point `V7` to the directory with the V7 downloads and `V6` to the V6 revision 2 calendar ZIP. Use Python with PyArrow. Read segment identifiers as strings. The reviewed assignments in `cnn_review.csv` are inputs. The code checks calendar membership, page keys, counts and supplement IDs. Reassessing the captions requires the underlying recordings.

```sh
python3 coverage/cnn_v7.py "$V7" "$V6"
python3 -m unittest discover -s coverage
```

To reproduce the patch, use the V7 reproduction package's CNN parser and Requests. Set `PRIVATE` to a private working folder. The first command contacts CNN, caches responses and skips saved results. Live pages may change. The second writes a separate restricted Parquet file and the public index. Match on `source,source_row` and confirm that `old_sha256` equals V7's `text_sha256` before substituting text. Recompute text-derived fields if exporting a new corpus.

```sh
python3 coverage/cnn_recheck.py "$V7" "$PRIVATE"
python3 coverage/cnn_repair.py "$V7/cnn-transcripts.parquet" "$PRIVATE/cnn_patch.parquet" "$PRIVATE/raw/2003-11-25_lkl_00.json"
```

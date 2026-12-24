# Fox News transcript coverage, 2003–2022

[Counts by program and year](fox_news.csv) · [Fox News transcripts](https://github.com/notnews/fox_news_transcripts) · [V3.4 release](https://doi.org/10.5281/zenodo.25551634)

The Fox website collection contains a transcript or excerpt on **22,870 of 46,744 scheduled program-dates (49%)** across 30 programs. Including matching caption candidates brings the count to **30,469 (65%)**. Use the first figure when describing the text distributed in the website collection.

| Source added in order | New program-dates | Cumulative |
|---|---:|---:|
| Fox website | 22,870 | 22,870 |
| Internet Archive captions | 5,540 | 28,410 |
| UCLA captions | 2,059 | 30,469 |

The [recovery review](fox_recovery.md) and [early interviews](fox_early.md) bring the count to **38,003 of 46,744** after checking assignments and adding new text. [V3.5](https://doi.org/10.5281/zenodo.25598030) includes the selections. The table above preserves the earlier candidate counts.

## Why the source matters

For *The Five*, the website supplies text on 2,297 of 2,995 scheduled dates. Archive captions identify 677 additional dates. A researcher using only the website download would still need to obtain those captions separately.

A caption candidate requires a matching program, date and scheduled start hour. A partial transcript or an incorrect recording label can qualify. The calendar retains possible preemptions. Caption collections span different periods, so the number of additional dates also depends on which years were searched.

## Reading the data

The source is [the V3.4 caption inventory](https://github.com/notnews/fox_news_transcripts/blob/main/data/README.md#caption-inventory), specifically `inventory/broadcasts.csv` in `fox-inventory.zip`. The `show` field retains the release's program identifiers.

- `scheduled` counts expected program-dates. `website` counts those with a positive `n_transcripts`.
- `archive_added` counts positive `slot_with_text` on dates without website text. `ucla_added` counts positive `ucla_slot_text` on dates still unmatched.
- `any_text` sums those three contributions. A blank slot count supplies no evidence. It can mean the hour could not be tested.

Changing the order changes the credit each caption source receives. It leaves the total unchanged.

## How to read an apparent gap

Check the program and the hour separately. Keep the original schedule fixed, then attach each recording, transcript or excerpt with its own identifier. These examples illustrate why the release counts above stay separate from later case reviews.

| What might look missing | Evidence | How to count it |
|---|---|---|
| Program inside a longer recording | On September 25, 2015, [Pope Francis in America](https://archive.org/details/FOXNEWSW_20150925_210000_Pope_Francis_in_America) includes a *Special Report* opening about John Boehner. | Credit the identified program segment. Keep the earlier hour separate. |
| Changed airtime | On January 1, 2015, [the 5 p.m. recording](https://archive.org/details/FOXNEWSW_20150101_220000_The_OReilly_Factor) opens a Watters special. [The 8 p.m. listing](https://archive.org/details/FOXNEWSW_20150102_010000_The_Man_Who_Killed_Usama_Bin_Laden) names a different program. | Count the special once. Leave the scheduled hour in the calendar. |
| Different editions of one show | On November 10, 2015, [10 p.m. Hannity](https://archive.org/details/FOXNEWSW_20151111_030000_Hannity) examines campaign issues. The [1 a.m. recording](https://archive.org/details/FOXNEWSW_20151111_060000_Hannity) covers the debate. The [4 a.m. recording](https://archive.org/details/FOXNEWSW_20151111_090000_Hannity) also carries the recap. | Keep three airings and provisionally count two distinct editions. |
| A disputed website date | The [Schweizer transcript](https://www.foxnews.com/transcript/peter-schweizer-reveals-george-stephanopoulos-deep-ties-to-the-clintons) says May 19, 2015. Fox's [video index](https://www.foxnews.com/html-video-sitemap/2015/may/19) gives the [clip](https://www.foxnews.com/video/4243580346001) an image filename ending in 051815 and a timestamp equivalent to 11:07 p.m. Eastern on May 18. | Preserve the printed date and mark May 18 as likely. Check the May 19 evening broadcast separately. |

For an episode study, compare dialogue with both the proposed match and competing dates. A compilation can reuse several interviews and add new commentary. For a study of exposure, retain every airing. For a study of transcript length, distinguish an excerpt from a longer version even when both cover the same date.

## Was Geraldo really missing?

The release uses a weekend proxy for *Geraldo at Large*. It expects a program at 10 p.m. Eastern on both Saturday and Sunday. In [62 checks with links to both sources](fox_weekends.csv), only **six** regular episodes appear in the weekly ratings listings. All six were on Saturdays. Eight Archive recordings carry the regular title. The captions explain the difference.

| Decision | Hours | Evidence |
|---|---:|---|
| regular_supported | 6 | The listing, recording label and dialogue agree on Geraldo. |
| wrong_recording_label | 2 | Despite the label, the listing and captions identify a different program. |
| stossel_in_slot | 32 | The weekly listing and the Archive label both indicate Stossel, including one special. |
| other_listing | 20 | Both sources point away from the regular show. They can disagree on the replacement. |
| related_special_review | 2 | The listing names Geraldo Rivera Reports. Keep the possible connection to the regular show open. |

For example, the [October 14–20 listing](https://sonofthebronx.blogspot.com/2013/10/fox-news-channel-msnbc-cnn-and-hln_24.html) puts Geraldo on Saturday and Stossel on Sunday. On [November 2](https://sonofthebronx.blogspot.com/2013/11/fox-news-channel-msnbc-cnn-and-hln_6.html), the [recording labeled Geraldo](https://archive.org/details/FOXNEWSW_20131103_020000_Geraldo_at_Large) opens with Bret Baier introducing a special. On [March 15](https://sonofthebronx.blogspot.com/2014/03/fox-news-channel-msnbc-cnn-and-hln_21.html), [another Geraldo label](https://archive.org/details/FOXNEWSW_20140316_020000_Geraldo_at_Large) leads to a Justice investigation of the missing Malaysian airliner.

To reproduce the comparison, take the Saturday and Sunday 10 p.m. rows in the Fox News Channel table for each of the 31 linked weeks between October 2013 and May 2014. Compare the exact start in Eastern time, accounting for daylight saving, then read the captions on each recording labeled Geraldo. The weeks come from the four-network ratings posts indexed by *Son of the Bronx*. The sample has gaps and was chosen to investigate a discrepancy. Keep the original denominator. These decisions apply only to those hours and cannot rule out an airing elsewhere in the day.

## Two checks that change what counts

**Same episode on two dates.** Compare the [December 22](https://archive.org/details/FOXNEWS_20111223_010000_The_OReilly_Factor) and [December 30, 2011](https://archive.org/details/FOXNEWS_20111231_010000_The_OReilly_Factor) 8 p.m. Eastern editions of *The O’Reilly Factor*. Both introduce a highlights special. Of 8,090 distinct five-word sequences on December 30, 7,324 also appear on December 22. Only 69 appear on [December 29](https://archive.org/details/FOXNEWS_20111230_010000_The_OReilly_Factor). The match extends through all four quarters of the later text, so a shared opening alone cannot explain it. Count two airings and provisionally one edition. Both may reuse material from still earlier broadcasts.

The comparison uses lowercased runs of English letters and digits, ignoring punctuation. Each five-word sequence counts once per recording. The captions include ads. A high overlap in only one section could be a repeated interview.

**Same label, different content.** On [September 30](https://archive.org/details/FOXNEWS_20090930_230000_The_FOX_Report_With_Shepard_Smith) and [October 1, 2009](https://archive.org/details/FOXNEWS_20091001_230000_The_FOX_Report_With_Shepard_Smith), the 7 p.m. Eastern Archive labels say *Fox Report*. The saved captions contain a police-show disclaimer and theme. The separate [UCLA collection](https://github.com/notnews/lacc) has news captions for both slots. For October 1, check the file named `2009-10-01_1600_FOX-News_Report_with_Shepard_Smith.txt` in the restricted source. Shepard Smith leads with Elizabeth Smart’s testimony. A label-only join misses the value of that second source.

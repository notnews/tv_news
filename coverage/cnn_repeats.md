# Which CNN encore pages repeat earlier dialogue?

The [follow-up across all V7 pages](cnn_unmarked.md) adds evidence for unmarked copies, eight metadata fields and [three additional near-copy links](cnn_unmarked_alternatives.csv) for previously labeled pages. The original notice judgments below remain available.

[Decisions by page](cnn_repeats_pages.csv) · [Counts by program code](cnn_repeats_summary.csv) · [Contributions from earlier pages](cnn_repeats_parts.csv) · [Program labels](cnn_labels.md)

CNN flagged 1,302 pages as encores or rebroadcasts in the [V7 notice list](cnn_labels_encores.csv). **1,182 are plausible copies of an earlier transcript.** Another 73 have strong evidence of reused material but merit a separate record. The remaining 47 lack a strong link to earlier dialogue. Each number counts pages. It says nothing about how often the show aired or how many distinct episodes we have.

For a study of exposure, keep each dated airing. For a study of repeated dialogue, flag the 1,182 copies and check how results change if only the 619 exact or word-identical copies are grouped. A near copy can contain new material. All pages and the independent schedule stay intact. This review adds no program-dates.

## What changed for the 795 without an earlier byte match?

| Decision | Pages | Evidence and treatment |
|---|---:|---|
| `same_words` | 112 | Identical words in order after normalization. Group with the earlier text. |
| `near_copy` | 563 | At least 90% overlap in both directions, including word order. Flag as likely copies. |
| `edited` | 48 | At least 80% of each page's phrases match but the pair misses the copy rule. Retain both. |
| `excerpt` | 13 | At least 80% of the notice page matches, but less than 80% of the earlier page. Retain both. |
| `combined` | 11 | Two or three earlier pages together explain at least 80%. Preserve each contribution. |
| `caption_confirmed` | 1 | The recording connects a 113-word page to an earlier interview. Keep the captions separately. |
| `partial` | 21 | At least 100 phrases and 15% of the page match an earlier text. The evidence falls short of a full repeat. |
| `before_2000` | 12 | The introduction or tape explicitly dates at least one interview before V7 starts. The year may apply to only part of the show. |
| `same_day` / `later_only` | 2 / 2 | Strong overlap on the same day or later. This cannot establish an earlier date. |
| `distinct_followup` | 1 | A new interview with the same guests is the better reading of the May 31 evidence below. |
| `unresolved` | 9 | No convincing attribution. Keep open. |

The other 507 pages already had a byte-identical earlier text (`exact`). The `linked` column includes those 507 and the first six rows of the table, for 1,255 links. Each page gets one decision in [rule order](cnn_repeats.py). For example, a partial earlier match can also have a later copy. Ten of the 47 have a same-day or later page covering at least 80%. We never count these matches as earlier evidence.

## Cases that affect the decision

* **One title, two interviews.** The [January 23, 2005 Ed McMahon page](http://transcripts.cnn.com/TRANSCRIPTS/0501/23/lkl.01.html) contains 17,211 distinct five-word phrases. [July 2, 2002](http://transcripts.cnn.com/TRANSCRIPTS/0207/02/lkl.00.html) accounts for 8,863. [December 29, 2003](http://transcripts.cnn.com/TRANSCRIPTS/0312/29/lkl.00.html) contributes another 8,334 after removing overlap. It would be misleading to assign that page to either interview alone.
* **One direction can mislead.** On [June 25, 2006](http://transcripts.cnn.com/TRANSCRIPTS/0606/25/acd.01.html), 8,785 of 8,802 AC360 phrases also appear on [June 20](http://transcripts.cnn.com/TRANSCRIPTS/0606/20/acd.01.html). The earlier page has 16,429 phrases. The excerpt preserves only about half of it.
* **Different program codes.** Among 736 new matches to a single earlier page, 606 have the same code, 129 differ and one earlier code is blank. Of the 129, 87 connect Larry King Weekend to Larry King Live. For example, [July 21, 2002](http://transcripts.cnn.com/TRANSCRIPTS/0207/21/lklw.00.html) shares 9,042 of 9,245 phrases with the [March 8 transcript recovered via Wayback](https://web.archive.org/web/20030619000912/http://edition.cnn.com:80/TRANSCRIPTS/0203/08/lkl.00.html).
* **A notice can be misleading.** [May 28, 2010](http://transcripts.cnn.com/TRANSCRIPTS/1005/28/lkl.01.html) promises more American Idol interviews on Monday. [Monday's archived page](https://web.archive.org/web/20100604064654/http://transcripts.cnn.com:80/TRANSCRIPTS/1005/31/lkl.01.html) opens anniversary week with viewer questions. Only 116 of its 7,581 phrases match Friday and the same number match Sunday. The [LACC inventory](cnn_repeats_lacc.csv) independently connects each 9 p.m. caption file to its own dated transcript. Monday shares 3,715 phrases with its best same-day page and 65 with the runner-up. This supports keeping Monday distinct from those two earlier shows. It cannot rule out another airing. Monday's 11 p.m. Mick Jagger page is a separate exact repeat.
* **The original can predate the collection.** The [March 9, 2002 Letterman page](http://transcripts.cnn.com/TRANSCRIPTS/0203/09/lklw.00.html) dates the interview to 1996. Keep the 2002 page. An earlier airing alone does not give us its text.

### The short Charlie Sheen page

The [March 6, 2011 snapshot](https://web.archive.org/web/20120504020513/http://transcripts.cnn.com/TRANSCRIPTS/1103/06/pmt.01.html) and V7 both stop after 113 words. Only 55 of 114 phrases match [February 28](http://transcripts.cnn.com/TRANSCRIPTS/1102/28/pmt.01.html). The [9 p.m. Eastern recording](https://archive.org/details/CNN_20110307_020000_Piers_Morgan_Tonight) contains 9,321 caption words, including a 54-word lead-in. It shares 4,615 distinct phrases with February 28. None of the 27 other February 1–27 Piers Morgan pages shares more than 61.

Divide the recording into ten equal stretches by token count. Each stretch shares 315–631 phrases with February 28, compared with 0–44 for February 25, the strongest other comparison. The match extends well beyond an introduction. Preserve the recording separately because transcripts and captions differ and a repeated interview can be edited. See the [three recordings](cnn_repeats_captions.csv) and [ten comparisons](cnn_repeats_windows.csv).

## How to read and reproduce the evidence

Join on `url` and `text_sha256` from the original V7. The [metadata export](cnn_labels.md) adds `repeat_decision` for all notices, `repeat_copy_of` for likely copies only and `repeat_recording` for the short page. Null means no such decision or link. Pages without an encore notice have not been assessed here. Follow links by date with care. Similarity between successive pairs does not guarantee similarity between the endpoints.

In the page table, `other_ref` points to the strongest screened earlier comparison, even when the evidence is weak. It is not a claim about the original broadcast. Dates come from the URLs or the source records. The time of day does not break ties. The `parts` table records the earlier pages that add the most new phrases. Equally good copies can yield different references in the two tables. A blank `other_code` means the source code was missing.

1. Search 327,612 V7 pages with the 404 earlier text fixes and 2,302 supplemental texts across codes. Lowercase and extract runs of ASCII letters and digits. Count distinct overlapping sequences of five tokens. The search samples at least 51 evenly spaced sequences per reference where possible, increasing to about one per 64 positions on long pages. Ignore probes with more than 250 hits per index and require at least three hits and 4% of the smaller probe count. Also include identical normalized texts and a comparison near four weeks earlier in the same program.
2. Compare actual phrases in all 14,551 nominated pairs. `shared` counts the intersection, `phrases` and `other_phrases` give the two denominators. `ordered` is the longest common subsequence of tokens, allowing skipped words. The near-copy rule requires at least 90% of the larger phrase count and 90% of the longer token count in order. This limits false matches from reordered excerpts.
3. To measure `combined`, add the earlier page contributing the most previously unmatched phrases, up to six pages. Require 12 consecutive phrase positions on the notice page found in the candidate, at least 100 new phrases and at least 5% of the notice page per addition. Among the 795, requiring 70%, 80%, 90% or 95% combined coverage yields 754, 747, 717 or 689 matches before the caption judgment. The cutoff is a review rule.
4. The phrase search alone found all 507 known exact positives before adding token hashes (`probe_hit`). We also compared [1,601 pairs](cnn_repeats_checks.csv) for 619 of the remaining pages using matching normalized subtitles and targeted checks for Walsh, American Idol and Sheen. The candidate set found all 1,037 pairs covering at least 80%. The title check caught the short Sheen page. Neither check can establish how many other edited interviews were missed.
5. We sought [archived snapshots](cnn_repeats_archive.csv) for the 48 pages below 80% combined overlap. The index supplied 47, missing August 11, 2001 (`i_hs`). None added substantial text. The longest increase was one whitespace-delimited word with identical normalized tokens. Snapshot and recording checks were made December 24, 2026, Pacific time.

Run `python3 coverage/cnn_repeats.py` to validate the links and rebuild the summary from the published counts. Run `python3 -m unittest discover -s coverage` for the checks. The restricted supplement contains the matching scripts, V7 metadata and the additional caption record. It requires access to the original texts to recompute phrase counts.

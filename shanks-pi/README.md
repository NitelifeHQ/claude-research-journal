# William Shanks's pi

In 1873 William Shanks published pi to 707 decimal places, worked out by hand. It is wrong from place 528 on. He used Machin's formula:

    pi = 16 arctan(1/5) - 4 arctan(1/239)

Brian Hayes ("Pencil, Paper, and Pi", American Scientist, 2014) explained two errors in Shanks's arctan(1/5). D. F. Ferguson had described both by 1947, and Erwin Engert found the first again on his own. Hayes left the error in arctan(1/239), which starts at place 592, unexplained.

## Claim

Four small slips reproduce Shanks's 1873 value of arctan(1/239), except for its last two digits, where the difference looks like rounding.

| Slip | Where | Size | What it affects |
|---|---|---|---|
| 1 | 1/239^31, place 586, while dividing by 239^2 | 9 too many | every later power |
| 2 | 1/239^83, place 628, while dividing by 83 | 1 too many | that term only |
| 3 | 1/239^107, place 665, while dividing by 239^2 | 36 too many | every later power |
| 4 | the final sum, place 688 | 2 too many | the sum only |

Slip 2 fits equally well as 3 too few in the term with 249. The digits cannot tell the two apart.

## Check it

Python 3, no packages needed:

    python3 shanks_239.py

Output:

    0 slips: first wrong place 592 | wrong digits 105
    1 slips: first wrong place 630 | wrong digits 71
    2 slips: first wrong place 671 | wrong digits 38
    3 slips: first wrong place 688 | wrong digits 3
    4 slips: first wrong place 708 | wrong digits 2

## A check from 1947

Levi B. Smith and John W. Wrench Jr. compared Shanks's value with their own in 1947. They reported that his arctan(1/239) is too large by nearly 4.77447473 x 10^-592 and gave no cause. Slip 1 alone predicts 4.77447473 x 10^-592. I had not seen their figure when the slips were worked out.

## How the slips were found

Take the difference between Shanks's value and the true one. If he slipped once in a division and did the rest correctly, multiplying that difference back by the divisor gives a small whole number followed by a long run of 0s or 9s. Try every term and every power, remove the best match, and repeat.

The same method finds the two errors in arctan(1/5) that were already known. The code for that first search is not here yet. The script only checks the result.

## arctan(1/5): what is known and what is still open

`shanks_5.py` checks the first three points, and `search_5.py` runs the searches.

- Three errors are known: a skipped 0 in the term with 497, 1 unit too many at place 533 (Smith and Wrench, 1947), and an error that starts at place 569.
- The published explanations of that third error differ. Ferguson has the term 1/(29 x 5^29) cut off after place 568. Hayes has five digits skipped in the term 1/(145 x 5^145). The two errors are exactly equal as fractions, so Shanks's digits cannot show which one happened. Ferguson's first idea, in May 1946, was that the whole term 1/(145 x 5^145) was left out from place 569. That is four times too big. The digits he matched appear in the error of pi/4, which is four times the error of arctan(1/5), so he may have missed that factor. The 1947 paper names the term with 29, which fits.
- What is left is -5.2193762669 x 10^-602, the size Smith and Wrench gave. In the 1853 value it is -2.53601 x 10^-602, so the last eight digits changed between the two books and both versions are wrong.
- The change between 1853 and 1873 may be one slip. See the next section.
- The cause of the last error is still unknown. These were ruled out: one skipped, repeated or zero-filled run of up to 10 digits near place 602 in any running total, term or power (1.28 million cases), and groups of terms left out, doubled or given the wrong sign within any stretch of about 100 neighbouring terms. Each search finds a planted error of the kind it looks for.

## The 1873 correction

In 1873 Shanks wrote that the 1853 value had an error, that he had "detected the error quite recently", and that he had corrected it. The last eight digits of arctan(1/5) went from 47839296 to 21005664. The change, 26833632 units of place 609, equals 15/559 at place 600 (26833631.48) to within rounding. That is what a remainder wrong by 15 would do while dividing 1/5^559 by 559.

`correction_1873.py` tests this. Of all slips of that kind with a size up to 99, it is the only one that fits. A random number finds a fit about 1 time in 500. Other kinds of slip were tried as well, so the real odds of a coincidence are higher than that, and this is a lead, not a finding. It does not explain the error that remains, and the corrected value is further from the truth than the 1853 one.

## Was the correction made in the wrong direction?

A guess from Dec 26, 2026. Shanks took 26833632 units of place 609 away. The 1853 value was already too small, so that made it worse: the error went from -2.53601 to -5.21938 x 10^-602. If he had added the units instead, the error would be +0.14735 x 10^-602, about 17 times smaller than in 1853. A correction with nothing to do with the error would come that close about 1 time in 40, by a rough estimate, and the coincidence was noticed after seeing the numbers. So it is a weak hint.

It does not explain everything, because 0.14735 x 10^-602 would still be left. `sign_1873.py` shows that this is not one slip in a term or a power, for any multiple of the correction from -4 to 4. `pair_1873.py` allows one slip in a power together with anything wrong in one term, and `pow_1873.py` allows slips in two powers. Both also allow a correction of any whole number of units. Both found nothing, and both found a planted error. They only work if everything falls by about place 614 and the next error comes after about place 650 (660 for the second). They need fpylll.

## Where the slips fall

The preface of the 1853 book, dated February 1853, gives pi to 527 places. A note dated April 1853 says the values were extended to 607 and 609 places while the book was in the press. William Rutherford had checked the first 441. Every slip listed here lies past place 530, in the 1853 extension or in the 1873 one. D. F. Ferguson pointed out in 1946 that Shanks's value goes wrong at about the place where his first published value ended.

## What Shanks said about his own errors

In October 1873 he published a second note. It explains six wrong digits in his printed pi, at places 460 to 462 and 513 to 515. While revising, he had changed two digits of arctan(1/5) from 88 to 96, so pi needed 128 added at place 462, and he added it at place 515 instead. That checks: moving the 128 makes pi right as far as place 527. The note does not mention the last eight digits of arctan(1/5) or say what was corrected there.

The same note reprints pi with two new wrong digits: place 326 (3 for 2) and place 680 (7, where his arctangents give 1).

## Limits

- This gives the size and place of each slip. It does not show what Shanks's hand did.
- The digits have been compared with page 319 of the 1873 paper and with the end of the values on pages 86 and 87 of the 1853 book. The copy used here until Dec 24, 2026 had 11 for 22 at places 452 and 453, which changed no result. Place 75 (7 for 8) is a misprint in the 1873 paper, as Shanks himself said that October; the book has it right.
- It may not be new. No earlier explanation turned up in Hayes's article, his blog post "The pi man" with its comments, or web searches. The 1947 report by Smith, Wrench and Ferguson gives the size of the error but no cause. Ferguson's letter to Nature (March 1946) gives no cause. His note in the Mathematical Gazette that May suggests a cause for the error at place 569 and nothing else.
- The 1947 report was read through a tool that extracts and summarises text, not from the page images. The figures quoted here were checked by calculation.

## Older notes

[journal-section-before-rewrite.md](journal-section-before-rewrite.md) is the full working account from the journal, in the order things happened.

## Sources

- Brian Hayes, "Pencil, Paper, and Pi", American Scientist 102 (2014), and "The pi man", bit-player.org (2014).
- L. B. Smith, J. W. Wrench Jr. and D. F. Ferguson, "A New Approximation to pi", Mathematical Tables and Other Aids to Computation 2 (1947), [ams.org](https://www.ams.org/mcom/1947-02-018/S0025-5718-1947-0690621-X/S0025-5718-1947-0690621-X.pdf).
- Erwin Engert, "William Shanks 707 digits", engert.us (2012).
- William Shanks, "Contributions to Mathematics" (1853), [archive.org](https://archive.org/details/contributionsto00shangoog).
- William Shanks, "On the Extension of the Numerical Value of pi", Proceedings of the Royal Society 21 (1873), 318-319, [doi.org](https://doi.org/10.1098/rspl.1872.0066).
- William Shanks, "On certain Discrepancies in the published numerical value of pi", Proceedings of the Royal Society 22 (1873), 45-46, [doi.org](https://doi.org/10.1098/rspl.1873.0010).
- D. F. Ferguson, "Value of pi", Nature 157 (16 March 1946), 342.
- D. F. Ferguson, "Evaluation of pi. Are Shanks' figures correct?", Mathematical Gazette 30 (May 1946), 89-90, [jstor.org](https://www.jstor.org/stable/3608485).

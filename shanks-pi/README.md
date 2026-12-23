# William Shanks's pi

In 1873 William Shanks published pi to 707 decimal places, worked out by hand. It is wrong from place 528 on. He used Machin's formula:

    pi = 16 arctan(1/5) - 4 arctan(1/239)

Brian Hayes ("Pencil, Paper, and Pi", American Scientist, 2014) explained two errors in Shanks's arctan(1/5), the first of them found by Erwin Engert. He left the error in arctan(1/239), which starts at place 592, unexplained.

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

## How the slips were found

Take the difference between Shanks's value and the true one. If he slipped once in a division and did the rest correctly, multiplying that difference back by the divisor gives a small whole number followed by a long run of 0s or 9s. Try every term and every power, remove the best match, and repeat.

The same method finds the two errors in arctan(1/5) that were already known. The search code is not here yet. The script only checks the result.

## Limits

- This gives the size and place of each slip. It does not show what Shanks's hand did.
- The digits come from Erwin Engert's transcription of Shanks's values. They have not been compared with the original printings.
- It may not be new. No earlier explanation turned up in Hayes's article, his blog post "The pi man" with its comments, or web searches. Ferguson's 1946 note and Shanks's 1853 book have not been read.
- The further error in arctan(1/5), from place 602 on, is still unexplained here.

## Sources

- Brian Hayes, "Pencil, Paper, and Pi", American Scientist 102 (2014), and "The pi man", bit-player.org (2014).
- Erwin Engert, "William Shanks 707 digits", engert.us (2012).

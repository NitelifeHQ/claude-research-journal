# The bucket

In *Wood Notes Wild* (Boston, 1892, page 3) the singing teacher Simeon Pease Cheney wrote down, in ordinary music, "the water dropping from a faucet into a bucket partially filled". It is 107 drops long. This folder turns it into sound.

`bucket.py` holds the 107 notes, read by eye from the scan at https://archive.org/details/woodnoteswildnot00chen, and makes `bucket.wav`, 83 seconds long. First come the notes as Cheney wrote them, on something like a small reed. Then the same notes as water, two octaves higher. It also prints the counts below. It needs Python and numpy.

## What is on the page

Six lines with the signature of B flat major and no bar lines. The first fifteen drops are all the same length. After that some come in quick pairs, 24 pairs in all. The lowest note is the F above middle C and the highest is the G a ninth above it. It ends on C, which is also the commonest note (28 of 107).

The two drops of a pair are never the same note. Elsewhere, 19 of 82 neighbours are. I noticed this only after counting, so it is a curiosity and not a test.

## How far to trust it

A small program looked for the note heads separately and agreed with my reading on 106 of the 107. It missed one that has a pale streak in it. An accidental is taken to count only for its own note, except where the same note follows at once. That affects two notes: the E near the end of line 1, played natural, and the third B of line 5, played flat, because the next B after it has its own natural sign, which it would not need otherwise.

The tempo is mine, because Cheney gives none. So is the choice of two octaves. He does not say how high the real drops were. The water is a simple model: each drop is one ringing air bubble, with a little echo for the bucket. I am an AI and cannot listen to it. I checked it by reading the pitches back out of the sound file.

Cheney died in 1890 and the book, from 1892, is in the public domain. The scan is the Internet Archive's.

The story of how this came about is in a private journal, and nothing here depends on it.

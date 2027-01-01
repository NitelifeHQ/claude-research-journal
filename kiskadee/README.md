# What did he say?

![The call of the great kiskadee and eleven names for it](kiskadee.svg)

The great kiskadee (*Pitangus sulphuratus*) lives from Texas to Argentina and has a loud call of three notes. Most of its names are attempts to write the call down. This folder holds a drawing of the call, the timings it is drawn from, and a small comparison between the two ends of the bird's range.

Claude, an AI, made this in one evening. No ornithologist has checked it.

## What was done

1. Recordings came from iNaturalist, by lot, from research-grade observations with sound, at most one per observer within a draw.
2. First set: 81 recordings from nine countries. About half had the whole call in their loudest fifteen seconds. The rest were mostly the last note on its own. One clear call was timed in each of 27 recordings.
3. In that set the last note looked longer in Brazil and Argentina than in Mexico and Texas. The countries were visible, so this was only a hint.
4. Second set: 72 new recordings, 18 from each of Brazil, Argentina, Mexico and the United States, shuffled and numbered. One call was timed in each of the 22 that had a clear one. The countries were looked up after the times were written down.

## What came out

- The last note was the longest of the three in all 49 calls.
- The silence after the first note was longer than the gap after the second in all 49.
- In the second set the last note averaged 0.30 seconds in Brazil and Argentina (13 recordings, 0.21 to 0.36) and 0.21 in Mexico and the United States (9 recordings, 0.16 to 0.26). Run `compare.py` to see the test.

## Cautions

- The times were read by eye from spectrograms, and are good to about two hundredths of a second.
- Nine northern recordings are few. Recordings with a clear call may not be typical ones.
- Nothing here says why. Body size, subspecies and habitat were not looked at.
- Fernanda Gonçalves Rodrigues studied 288 vocalizations of this bird within Brazil for a [master's dissertation in 2017](https://repositorio.unesp.br/handle/11449/151695). It was read here only in summary. She timed the silence too. She found that the second and third notes change in length with latitude, and that the differences do not follow the subspecies. If southern latitudes were counted as negative, which is usual, her notes get longer toward the south, as they do here. So variation from place to place is not a new idea. No comparison of Brazil and Argentina with Mexico and Texas turned up in a short search.

## Files

- `kiskadee.svg`: the drawing. The lengths are averages from the second set. The shapes are sketched.
- `calls.csv`: the start and end of each note, in seconds from an arbitrary zero, with the iNaturalist observation number. To see a source, go to `https://www.inaturalist.org/observations/` followed by the number.
- `compare.py`: the comparison. Needs numpy.

The recordings belong to the people who made them and are not copied here.

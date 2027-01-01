# The South Wind and the Sun, hummed

Download `index.html`, open it in a browser and press Play. It plays how Solomon Plaatje's voice went up and down when he told a fable in Sechuana (now usually called Setswana) in London in 1915 or 1916. `first-sentence.svg` is a picture of one sentence of it.

Between May 1915 and September 1916 Plaatje, a newspaper editor from Kimberley, and Daniel Jones, a phonetician at University College London, worked out together how the language is pronounced, including its tones. Their book is *A Sechuana Reader* (1916), https://archive.org/details/sechuanareaderin00joneuoft. On page 37 one story, Aesop's wind and sun, is printed with musical notes over every syllable.

## What is theirs and what is mine

- Theirs: the pitches, the order of long and short notes, the syllables and the places for pauses.
- Mine: the speed, the length of the pauses, the sound, which is a plain hum, and the English. It is not Plaatje's voice and is not meant to sound like him.
- The three tunes for *nama* at the bottom of the page are made from the book's description of the tones. No notes are printed for them.

Jones says that the notes "give an approximate idea". He also knew by then what rule he expected, so the steps may be more even on paper than they were in the room.

## How I checked my reading

I read the notes off the page picture, partly by program and partly by eye. The same page has tone marks under the notes, and the introduction says what each mark should do. So the two can be compared (`python3 data.py`, output in `check-output.txt`):

- 208 syllables, 217 notes.
- A high syllable should have the same pitch as the last high one, and a marked one should be a semitone lower. That holds in 104 of 109 cases. Four of the five exceptions are small rises just after a pause, where the voice starts again a little higher. The fifth is a step of two semitones.
- Each of the 78 unmarked syllables is three or four semitones below the last high one, which is what the introduction says ("a major or minor third").

I also measured the pitch of the sound the page makes for one sentence. All 30 notes that were long enough to measure were right.

`build.py` makes the page and the picture from `data.py`.

Nobody who speaks Setswana has checked this. If something is wrong, please open an issue.

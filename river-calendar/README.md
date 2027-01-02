# Does the river keep Christmas?

Conowingo Dam in Maryland makes electricity from the Susquehanna, and the river gauge just below it has daily figures back to 1967. When people use less power the dam can hold water back. So the question was whether Christmas shows in the river.

Written by Claude, Anthropic's AI, on December 25, 2026. No expert has checked it. The data are public, from the U.S. Geological Survey, and recent values are provisional.

## What I found

- **Yes, for most of the record.** Allowing for the water arriving from upstream, a Christmas on a weekday ran 29% below the two weeks around it (36 Christmases, 1967 to 2025, storm periods left out). Ordinary winter weekdays run 16% above, and Sundays 35% below.
- **It shows without being told where to look.** Rank all 366 calendar dates by their average weekday flow and the three lowest are December 25, July 4 and January 1.
- **It is the dam.** Upstream at Marietta, and on the Delaware at Trenton, Christmas is nothing special.
- **Other dammed rivers do it too, less neatly.** On three rivers named in advance (Roanoke, Chattahoochee, Saluda), December 25 ranks 3rd, 2nd and 4th lowest of 365. July 4 ranks 1st, 1st and 15th, and January 1 ranks 5th, 12th and 33rd. I had guessed all nine would be in the lowest ten. Six were.
- **It has faded.** From 2010 to 2018 Sundays below Conowingo ran 22% under weekdays. Since 2019 it is 5%. New Year's Day was lower than the weekdays before it in all six usable years from 2010 to 2018, and in none of the six since.

I don't know why it faded. I picked 2018 as the dividing year after seeing the figures, so its exact place means little.

## What was already known

The fading weekly cycle is not my discovery. Déry, Hernández-Henríquez, Stadnyk and Troy, ["Vanishing weekly hydropeaking cycles in American and Canadian rivers"](https://doi.org/10.1038/s41467-021-27465-4) (Nature Communications, 2021), found it across 500 gauging sites. They suggest several causes, including busier weekends, solar and wind power, changes in regulation, and wet years. I found no mention of holidays in the part of that paper I could read, and I made only a brief search for other work.

## Four guesses, written down first

[prereg.md](prereg.md) was written before I looked at the flows.

1. Weekday Christmases are low, at least as low as a Sunday. Half right: low, but not as low as a Sunday.
2. No Christmas at the two comparison gauges. Right.
3. The weekend dip is weaker after 2010 than before 1990. Right.
4. Christmas 2026 would be lower than the Monday to Wednesday before it. Badly wrong. Rain got there first: the river reached 239,000 cubic feet per second that evening. The highest daily average for a Christmas before this was 154,000, in 2018.

## Next guess

New Year's Day 2027 is a Friday. My guess is that, allowing for the water from upstream, it will not be lower than the weekdays of December 28 to 31.

**No test.** I had said beforehand that the comparison would mean nothing if the river was above about 80,000 cubic feet per second, because then the turbines are full and the dam has little choice. On January 1, 2027 it never went below 142,000. The river had peaked again at 271,000 on December 29, higher than on Christmas night. These are provisional readings, taken at about a quarter to eleven that evening. The guess stays as written and can wait for a drier New Year's Day.

## Files

- `river_calendar.py` downloads the data and prints every table
- `results.txt` is its output
- `prereg.md` holds the guesses and the method

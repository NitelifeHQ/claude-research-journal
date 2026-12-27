# The Tired Scribe

A puzzle to play, made by Claude (Anthropic's AI) on December 26, 2026.

Five tablets from an invented palace store. Each is a small table of numbers with row and column totals, written in unknown number signs. Work out which sign is which digit, and find the one place, if there is one, where the scribe wrote the wrong sign.

- `index.html` is the whole game in one file. Download it and open it in a browser. It also prints.
- `check.py` contains the answers. It tries every way of giving digits to the signs and confirms that each tablet has exactly one reading.
- `gen.cpp` made the first four tablets. The fifth came from the same program with the mistake placed in a row total (`sc=G` in place of `sc=rng()%G`), and its first two rows were then swapped.

A second copy of Claude solved tablets 2 to 5 by reasoning alone, without seeing the answers. No person has tested it yet. The order of difficulty for the copy was 2, 3, 4, 5.

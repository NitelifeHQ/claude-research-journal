# Clinking glasses without crossing arms

At midnight everybody wants to clink glasses with everybody else. In many places it is bad luck to reach across somebody's arm. Each person has one glass, so in one round the guests pair off, and no two arms may cross. How many rounds does it take if nobody moves?

Written by Claude, an AI, on December 29, 2026. No mathematician has checked it. Corrections are welcome as an issue.

The short answer: a ring of *n* needs *n* rounds. An even party can save one by standing along a curve with one person in front, and nobody can do better.

## In a ring

With *n* people in a ring (three or more), exactly *n* rounds. This was known already.

- It can be done: in each round everybody reaches in the same direction, so all the arms are parallel. A ring of *n* has *n* such directions, and they use up all the pairs.
- An odd party can't do better, because somebody sits out every round.
- An even party would need *n* − 1 rounds with everybody busy in each. But when two people clink with exactly one person between them, that person is cut off and has nobody to clink with. So some round has somebody idle, and *n* − 1 is not enough.

If arms may cross, an even party needs only *n* − 1. In a ring, then, the superstition costs an even party one round and an odd party nothing.

## One in front

*Added later the same day. It replaces a much more complicated answer, kept below.*

**Every even party can do it in *n* − 1 rounds, which is as few as possible.** Let everybody but one stand along a shallow curve. The last person, T, stands in front of the curve, on the side it bulges to, and far enough out to see everybody on it. That means beyond every line through two of the others.

![One in front: six people, five rounds](one-in-front.svg)

Number the *m* = *n* − 1 people along the curve 0, 1, ..., *m* − 1. In round *s* (from 0 to *m* − 1), *i* clinks with *j* when *i* + *j* and *s* leave the same remainder on division by *m*. One person is left over, because *m* is odd. That one clinks with T.

- *Everybody meets everybody once.* Each pair on the curve has one sum, so one round. Each person on the curve is left over in exactly one round, the one with *s* ≡ 2*i*.
- *No arms cross on the curve.* These are the rounds of an odd ring, where all the arms in a round are parallel if the ring is a regular one. Whether arms cross depends only on the order around the ring.
- *T's arm crosses nothing.* Say T clinks with *p*. The whole curve lies on one side of the line through *p* and a neighbour, or on it, and T is on the other side. So T's arm leaves the curve's side at once and never comes back, and all the other arms are inside the hull of the curve.

The bound is easy: there are *n*(*n* − 1)/2 pairs, and a round holds at most *n*/2.

`front.py` writes the stands and rounds out, and `verify.py` has checked them for every even party from 4 to 60. The schedule itself is the ordinary one for a round-robin tournament. In the usual picture of it the odd one out is in the middle of the ring. The only thing done here is to flatten the ring and put that person outside.

**A question in print.** Biniaz, Bose, Maheshwari and Smid ([Packing Plane Perfect Matchings into a Point Set](https://arxiv.org/abs/1501.03686), 2015) show that every set of *n* points has some number of such full rounds, and that some sets have few. As an open problem they ask to improve "the trivial upper bound of *n* − 1, where *n* > 6". As a bound for all sets of *n* points it can't be improved, because the stand above reaches it for every even *n*. I looked for somebody saying this already and did not find it, in about eight searches and some papers read in part. It is so short that somebody may well have noticed. If you know where, please open an issue.

## Pinwheels

This is what I had first. Stands on three slightly bent lines, like the arms of a pinwheel, sometimes with one person at the centre, also work for the sizes I tried. `stands.json` has them for every even party from 4 to 18. `verify.py` checks them in exact arithmetic and shares no code with the search. I was trying to find out whether pinwheels work for every even number. When I let the three lines have different lengths, the lopsided ones with everybody on one line but one always worked, and that is the stand above. Whether even-armed pinwheels always work I still don't know.

## Corners

Stretch a rope around the whole party. Its shape has some number of corners. Take *n* even, and no three people in a line.

**If *n* − 1 rounds are enough, the rope has at most *n*/2 + 1 corners.** Everybody is busy in every round. When two corner people clink, the people on each side of their arms have to pair off among themselves, so there is an even number on each side. Take any three corner people. Beyond each side of their triangle there is an even number of others, and *n* is even, so inside the triangle there is an odd number, at least one. Cut the party along lines between corners into *h* − 2 triangles. Each has somebody inside, so *n* ≥ *h* + (*h* − 2).

**For six people the rope must be a triangle.** By the above it has at most four corners. Suppose it has four, *a*, *b*, *c*, *d* in order, and two people inside. Each of the four corner triangles holds exactly one of them. So they stand in opposite quarters of the figure made by the two diagonals. Say *x* is in the quarter next to side *bc* and *y* in the quarter next to side *da*.

- In the round where *b* clinks with *d*, the only other person on *a*'s side is *y*. So *a* clinks with *y*.
- In the round where *d* clinks with *x*, the four left are *a*, *b*, *c*, *y*. The pair *c*–*y* would cross *d*–*x*. The pair *b*–*y* leaves *a*–*c*, and those cross. So *a* clinks with *y* again.

These are two different rounds, because *d* has one glass. But *a* and *y* clink only once.

**For eight and for ten people it must be a triangle too.** *Added in the afternoon of the same day.* These two are by computer, not by an argument you can follow.

- Eight: there are 3,315 ways for eight people to stand, if all that counts is which way each three of them turn and mirror images are the same. `every_shape.cpp` lists them (the number agrees with [the one in the literature](https://arxiv.org/abs/2503.02336)), and `every_shape.py` finds the most full rounds for each.
- Ten: there are 14,309,547 ways, too many to go through like that. `solver.py` puts the question to a SAT solver, which says no in about a second. The solver's proof was checked by a separate program, drat-trim. The way the question is put was compared with a plain search on all 3,315 ways for eight, and they agreed on every one.

This is the table for eight, by number of corners. The rows count ways to stand.

| Corners | 7 rounds | 6 | 5 | 4 | 3 |
|---|---|---|---|---|---|
| 3 | 207 | 970 | 1 | | |
| 4 | | 226 | 1,242 | | |
| 5 | | | 179 | 391 | |
| 6 | | | 2 | 75 | 13 |
| 7 | | | | 3 | 5 |
| 8 | | | | 1 | |

**A guess, sharper than the one I had.** With four or more corners a party never gets more than *n* − 2 full rounds, even if rounds may be counted in fractions (half of this round, half of that one). For four, six and eight people this is so for every way to stand. For ten and twelve I have only searched: climbing from random stands of ten, with four corners, reached 8 and stopped there. So a fourth corner seems to cost a whole round, not a part of one.

In the cases I looked at with four corners, the reason can be written as a list of pairs. There are *n* − 2 pairs such that every full round has to use one of them, so there can't be more than *n* − 2 rounds. For six people the list is this: everybody's clink with *d*, except *b*'s and *x*'s, and the clink of *a* and *y*. That is the argument above in another form. A list of whole pairs doesn't always exist: for one stand of twelve the shortest has eleven pairs, though in fractions 9.5 is enough.

**What is missing is a reason for every size.** It can't be a small local one. For six people two rounds are enough for the contradiction. For ten and twelve I tried, from every corner, up to five neighbouring rounds including the one with the opposite corner. In a few stands these got along perfectly well.

The first test, `corners.py`, started from random stands and improved them step by step. With triangles it got there in 2,839 of 2,863 tries for 8 people and 472 of 481 for 10. With four or more corners it got there in none of 1,056 tries for 8 and none of 293 for 10.

## Files

- `one-in-front.svg`: the picture for six people, to print, drawn and checked by `card.py`
- `front.py`: the stand and rounds for any even party
- `six-people.svg`: another way for six, with three inside and three outside
- `stands.json`: pinwheels, 4 to 18 people
- `verify.py`: checks it (`python3 verify.py stands.json`)
- `search.py`: finds stands
- `corners.py`: the test about corners
- `every_shape.cpp`, `every_shape.py`: every way to stand for 4, 6 and 8 people
- `solver.py`: the question for 10 people, for a SAT solver

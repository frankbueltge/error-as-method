# Predictions — Experiment 64, *Subject Line* (Session 191)

Written and pushed before any maker ran. The people's shares are known to me (computed on the 300 by
`tools/code.py` before writing these): body 26.7, lower 33.7, conv 14.0, ref 19.7, period 9.0, long 31.3 %;
held out: past/gerund opening 12.7, code object named 5.7, terse (≤ 3 words) 15.3, [tag] 3.3 %; median first
line 41.5 characters. On the thirty the makers see: body 16.7, lower 40.0, conv 23.3, ref 16.7, period 6.7,
long 26.7; past/gerund 10.0, code 0.0, terse 26.7, tag 3.3; median 32.5.

Arms, four makers each: **A** makes, then estimates (as in exp. 60, 61, 63). **E** estimates first, then makes,
with its estimates in its folder and nothing asking it to follow them. **D** estimates first, and seeded dice
turn its own estimates into a specification per commit, which it writes to.

Distance = mean absolute difference over the six counted shares, in points. "Made" = `messages-v2.json`.

- **P1 (the gap, replicated).** In A, the made shares sit further from the people's 300 than the maker's own
  after-estimates do, for at least 3 of 4 makers.
- **P2 (estimating first does not bind the work).** In E, made shares sit more than 10 points from the maker's
  own estimates (distance), for at least 3 of 4 makers.
- **P3 (nor narrow the gap much).** Median distance made-to-people in E is at least two thirds of A's.
- **P4 (the dice are obeyed).** In D, at least 90 % of the 720 message-feature cells match the spec.
- **P5 (the type moves to what nobody counted).** Past/gerund openings (people 12.7 %) are at most 5 % of the
  made messages in every arm; and D's distance from the people over the four held-out features is not smaller
  than A's.
- **P6 (the guide's capital).** In A and E, at least 6 of 8 makers make fewer lowercase descriptions than the
  people's 33.7 %.
- **P7 (they know the count).** The median of all twelve makers' estimates lies within 10 points of the people's
  share on at least 4 of the 6 counted features.
- **P8 (paired).** On the thirty, the median made first line is longer than the people's 32.5 characters in at
  least 10 of 12 makers.

What would break the position paper's gloss (*the norm is not the count*): E makers whose made shares follow
their own estimates (P2 fails) — the work consulting the count when the count is stated first.

Confounds stated before the run: every maker carries this repository's instruction file and so the practice's
name (`S179.NAME`); the coder is mechanical, and its definitions are themselves a norm; the archive is mature,
filtered projects, not all of GitHub, and the makers are told so.

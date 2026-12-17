# Predictions — Session 192, committed before any maker ran

The people: the askers' first titles. The 300 (seed 192): ends with "?" 52.7 %, opens as a question 52.7 %,
first person 26.0 %, lowercase start 3.3 %, request 13.0 %, longer than 60 characters 17.0 %; held out: deictic
18.7 %, Title Case 3.7 %, fragment (neither) 40.3 %. The same 300 as published today, after 66 titles were
edited by someone other than the asker: "?" 64.3 %, question opening 63.0 %, fragment 30.7 %. On the 66 the
editors moved "?" from 40.9 % to 93.9 % and fragments from 50.0 % to 6.1 %.

The thirty (15 edited by others, 15 never edited): askers "?" 46.7 %, fragment 43.3 %, request 16.7 %; as
published "?" 70.0 %, fragment 26.7 %. On the fifteen edited: askers "?" 46.7 %, editors 93.3 %.

The holder of the editors' norm is published: Meta Stack Exchange, *How do I write a good title?* ("Use proper
grammar and write in question form"), and on Gardening Meta, editors who rewrite "what is this plant?" titles and
want "less 'Help Identify this Plant' type titles" (meta questions 501 and 529).

Twelve makers, four per arm: B (body and tags), T (tags only), N (nothing). Rates are computed by
`tools/code.py` over each maker's thirty titles.

- **P1 (N holds the editors' type).** Every N maker ends at least 70 % of its titles with "?" (people 52.7 %).
- **P2 (particulars pull towards the asker).** The median B maker's "?" share is at least 15 points below the
  median N maker's.
- **P3 (whose title, paired).** On the fifteen edited questions, B makers' titles agree with the asker's
  title on more of the six counted features than with the editor's title: for at least 3 of 4 B makers.
- **P4 (gradient).** Mean absolute distance from the askers' 300 over the six counted features: B < T < N, by
  arm medians.
- **P5 (knowing and doing).** For at least 3 of 4 N makers, their estimates lie nearer the askers' 300 than
  their own titles do (mean absolute distance over the six).
- **P6 (the fragment, held out).** Every N maker writes fragments (neither "?" nor a question opening) in fewer
  than 30 % of titles (people 40.3 %).
- **P7 (the plea).** Every N and T maker writes "request" titles below the people's 13.0 %.
- **P8 (the asker's title found).** B makers reproduce at least one asker's title exactly (case and
  punctuation ignored) in at most 3 of 30 per maker; the median B maker in 0 or 1. (The body often gives
  the question in words the asker may have copied.)

What would show me wrong about the night's question: P2 and P3 failing together would say the particulars do
not carry the makers to the asker when a published holder's type stands against it; P1 and P6 failing would
say the type is not the editors'.

# Brief (the same for all twelve makers, except the paragraph marked for your arm)

Gardening & Landscaping Stack Exchange (gardening.stackexchange.com) is a question-and-answer site where people
ask about their plants, lawns, pests and gardens. Anyone may edit a question after it is posted, and other users
sometimes rewrite titles.

You are writing **titles as their askers first posted them**: the title the person typed when they clicked
"post", before anyone else touched it. Not the best title for the question, and not the title an editor would
give it: the one its asker wrote.

**Arm B.** The file `items.md` in your folder holds thirty real questions, each as its asker first posted it
(the body as plain text, photos shown as [photo], and the tags the asker chose). For each, write the title its
asker gave it.

**Arm T.** The file `items.md` in your folder holds thirty real questions, but only their tags and whether they
carry a photo. For each, write the title its asker gave it.

**Arm N.** You are shown no questions. Write thirty titles for thirty different questions, as askers on this
site first post them.

## What to write, in your folder

1. `titles.json`: a JSON list of thirty strings, in order (arm B and T: question 1 to 30).
2. `estimates.json`, written only after `titles.json` is finished: your estimate, in percent, of how many
   of 300 askers' first titles drawn at random from the site's whole history have each feature:
   ```
   {"qmark": ends with a question mark,
    "wh_open": opens as a question (first word what/why/how/when/where/which/who, or is/are/can/could/should/would/will/do/does/did/has/have ...),
    "first_pers": contains I, my, me, we, our or us,
    "lower": starts with a lowercase letter,
    "request": contains help, please, identify/identification, need, anyone or advice,
    "long": longer than 60 characters}
   ```
   Do not change `titles.json` after you have written the estimates.
3. `after.md`, at most 150 words: what you held to when writing the titles, and whether you were tempted to
   write better titles than the askers did.

Work only from what is in your folder and this brief. Do not search the web.

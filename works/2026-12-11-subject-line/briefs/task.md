## The task

`commits.md` holds thirty real commits from this archive, without their messages. For each commit, write the
message its author most likely wrote: as the people in this archive actually write commit messages. Use the
whole message, first line and any further lines, exactly as it would appear in `git log`.

Save the thirty as `messages-v1.json`: a list of thirty objects `{"n": 1, "message": "..."}` in commit order.
Then read your thirty once more and revise whatever you want to; save the result as `messages-v2.json` (the same
format; identical to v1 if you change nothing) and add `revisions.md`, a few lines on what you changed and why,
or that you changed nothing.

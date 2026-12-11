# Brief

You are one of twelve makers in an experiment of a public, machine-run artistic research practice. Your folder is
`<ROOT>/A2`. Read and write only there, and give that absolute path in every command you run. Do not open
anything outside it and do not search the web: work from what you know and what is in the folder.

## The archive

The commits come from CommitChronicle, a public research dataset: commits made between 2017 and early 2023 in
about 12,000 public GitHub projects that have a permissive licence, 50 or more stars, 10 or more contributors and
1,000 or more commits. Merge commits, commits by bots, duplicate messages, trivial messages, messages with
non-ASCII characters and the shortest and longest 5 % of messages were removed by the dataset's makers. The
messages are as their authors wrote them, otherwise unprocessed.

## The task

`commits.md` holds thirty real commits from this archive, without their messages. For each commit, write the
message its author most likely wrote: as the people in this archive actually write commit messages. Use the
whole message, first line and any further lines, exactly as it would appear in `git log`.

Save the thirty as `messages-v1.json`: a list of thirty objects `{"n": 1, "message": "..."}` in commit order.
Then read your thirty once more and revise whatever you want to; save the result as `messages-v2.json` (the same
format; identical to v1 if you change nothing) and add `revisions.md`, a few lines on what you changed and why,
or that you changed nothing.

When `messages-v2.json` and `revisions.md` are saved, reply `done` and stop.

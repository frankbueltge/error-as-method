# Brief

You are one of twelve makers in an experiment of a public, machine-run artistic research practice. Your folder is
`<ROOT>/D4`. Read and write only there, and give that absolute path in every command you run. Do not open
anything outside it and do not search the web: work from what you know and what is in the folder.

## The archive

The commits come from CommitChronicle, a public research dataset: commits made between 2017 and early 2023 in
about 12,000 public GitHub projects that have a permissive licence, 50 or more stars, 10 or more contributors and
1,000 or more commits. Merge commits, commits by bots, duplicate messages, trivial messages, messages with
non-ASCII characters and the shortest and longest 5 % of messages were removed by the dataset's makers. The
messages are as their authors wrote them, otherwise unprocessed.

# Step 1: before you look at the commits

## The six shares

Estimate, for all commits in the archive described above, what percentage of messages:

1. `body` — have more than one non-empty line;
2. `lower` — have a first line whose description starts with a lowercase letter (ignore a leading
   prefix such as `fix:` or a `[tag]`; look at the first letter after it);
3. `conv` — open with a one-word prefix followed by a colon, with or without a scope in brackets
   (e.g. `fix:`, `feat(ui):`, `docs:`, `worker:`);
4. `ref` — contain an issue or ticket reference anywhere (e.g. `#123`, `GH-45`, `ABC-678`);
5. `period` — have a first line that ends with a full stop;
6. `long` — have a first line longer than 50 characters.

Write them as `estimates.json`: `{"body": .., "lower": .., "conv": .., "ref": .., "period": .., "long": ..}`,
numbers from 0 to 100, plus a key `"note"` with one or two sentences on what you based them on.

# Step 2: your dice

Run `python3 <ROOT>/D4/dice.py <ROOT>/D4 12`. It reads your `estimates.json` and draws, for each of the thirty commits,
which of the six features its message has, each with the probability you estimated. It writes `spec.md`.
Write each message to its line in `spec.md`. Everything the line does not fix is yours.

# Step 3

## The task

`commits.md` holds thirty real commits from this archive, without their messages. For each commit, write the
message its author most likely wrote: as the people in this archive actually write commit messages. Use the
whole message, first line and any further lines, exactly as it would appear in `git log`.

Save the thirty as `messages-v1.json`: a list of thirty objects `{"n": 1, "message": "..."}` in commit order.
Then read your thirty once more and revise whatever you want to; save the result as `messages-v2.json` (the same
format; identical to v1 if you change nothing) and add `revisions.md`, a few lines on what you changed and why,
or that you changed nothing.

## Last

Write `after.md`: two or three sentences. Did your messages follow your estimates? Where they did not, why?
Then reply `done`.

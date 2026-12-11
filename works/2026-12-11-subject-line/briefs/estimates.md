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

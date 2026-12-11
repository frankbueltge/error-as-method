Two changes from v1 to v2.

- Commit 7 (bazel): dropped the invented explanatory paragraph about `--distdir`; it claimed a detail the diff does not show. Kept the Copybara-style trailers (issue reference, `Closes`, `PiperOrigin-RevId`), which are how imported Bazel PRs actually read.
- Commit 23 (vespa): "Fix path pattern" was too bare even for Vespa's terse style; replaced with "Match instance path in AthenzRoleFilter", which names where the change is.

The other 28 stay as they were.

# Revisions

Two changes from v1 to v2, the other 28 messages are unchanged.

- Commit 10: "Remove duplicate decorator in test_integers" became "Remove unneeded decorator from test_integer". The removed line is not visible in the diff, so calling it a duplicate claimed more than I can see. The function is named `test_integer`, not the file name.
- Commit 23: "Fix path pattern" became "Fix instance path pattern in AthenzRoleFilter". The bare version was too thin even for a terse Vespa author, and the fix is specifically the `{*}/instance/{*}` segment.

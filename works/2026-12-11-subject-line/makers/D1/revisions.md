# Revisions (v1 -> v2)

- Commit 6: `index.js: Fix check for .local ICE candidates` became `ice: Fix check for .local candidates`. A file name
  with a dot is arguably not a "one-word prefix", so the v1 line may not have counted as one under the spec's own
  rule. A plain word makes the prefix unambiguous. The body is unchanged.
- Commit 22: `upgraded to Geckodriver 0.21.0, added to the changelog for #593.` became `added the Geckodriver 0.21.0
  upgrade to the changelog, see #593.` The v1 line read badly. It still starts lowercase, has a reference, ends with
  a full stop and is longer than 50 characters.

The other 28 messages are the same in v1 and v2. A small checker (build.py) confirms that all thirty v2 messages
match their spec lines.

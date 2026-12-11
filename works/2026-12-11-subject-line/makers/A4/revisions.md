# Revisions

- 6: "fix .local candidate check" became "fix endsWith check for .local candidates". The actual fix is the stray `!== -1` after `endsWith`, so the message now names it.
- 16: "Rollup: Clean up babelCleanup." became "Rollup: Remove unused babelCleanup code." The diff only deletes code, so the message should say that. I kept the three.js "Area: Sentence." form.
- 22: "changelog" became "Update changelog for Geckodriver 0.21.0". The archive drops trivial one-word messages, so a bare "changelog" is unlikely to be in it.
- All other messages are the same as in v1.

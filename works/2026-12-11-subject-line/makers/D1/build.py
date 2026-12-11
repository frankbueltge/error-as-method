import json, re, sys
folder = sys.argv[1]
M = [
"Use artist image as current cover if no cover found and info plugin is enabled",
"Add interactive marker to cartesian impedance example controller",
"Support HTTP/2 protocol over TLS for the HTTP API service\n\nFixes #516.",
"Fix join on empty result sets (#112).",
"Add rawArgs to CommandContext and support decorated subcommands",
"ice: Fix check for .local candidates\n\nendsWith() returns a boolean, so comparing it with -1 was always true.",
"add debian_cc_deps and distrib_cc_library macro\n\nNeeded to build Bazel against system-installed C++ libraries on Debian.\n\nRELNOTES: None.\nPiperOrigin-RevId: 310151268",
"Replace proxy setting in package.json with setupProxy.js middleware.",
"UI: Add feed and template navigation links",
"tests: remove stale expect_fail marker from issue_134 integer test (#820)",
"Update lines tile when line height changes\n\nOtherwise highlights are drawn at the old position after changing the font size.",
"Update default Checkstyle version to 8.45.1, fixes #18762",
"Prow: Run integration tests for knative repos with docker-in-docker\n\nThis is needed to build test images with ko during the integration tests.",
"Stop excluding vendored files from cargo-tarpaulin coverage run",
"Remove search from data table v2 toolbar",
"remove obsolete babel class unwrapping from rollup config",
"Run phpstan on tests with the main config file",
"rename SELECTOR_BODY in ExpandableTable",
"Render functions and classes in browser repl output (MONGOSH-112)",
"simplify _FromDict.from_dict signature\n\nOnly pass the dict and the root class; the schema is taken from the class.",
"Examples: Add verification examples",
"added the Geckodriver 0.21.0 upgrade to the changelog, see #593.",
"Filter: Fix instance path pattern (#21043)",
"Fix promote section button display\n\nThe link button was stretched to the full width of the panel.",
"Remove switch_width from reaction field (#215).",
"fix typo in data representation answers",
"Show Sequelize errors in GraphQL error messages",
"[builtins] Use __APPLE__ instead of __MACH__ for alias definitions",
"Introduce LogEntryMetadata struct\n\nPart of #57: the log entry prologue is now parsed into a single value type.",
"Show refund status in swaps history #1234",
]
out = sys.argv[2]
json.dump([{"n": i + 1, "message": m} for i, m in enumerate(M)], open(f"{folder}/{out}", "w"), indent=1)
spec = json.load(open(f"{folder}/spec.json"))
def feats(m):
    lines = [l for l in m.split("\n") if l.strip()]
    first = lines[0]
    conv = bool(re.match(r"^\w[\w-]*(\([^)]*\))?!?:\s", first))
    desc = re.sub(r"^\w[\w-]*(\([^)]*\))?!?:\s*", "", first) if conv else first
    desc = re.sub(r"^(\[[^\]]*\]\s*)+", "", desc)
    fl = re.search(r"[A-Za-z]", desc)
    return {"body": len(lines) > 1, "lower": bool(fl and fl.group().islower()), "conv": conv,
            "ref": bool(re.search(r"#\d+|\b[A-Z][A-Z0-9]+-\d+\b", m)), "period": first.endswith("."),
            "long": len(first) > 50}
bad = 0
for s, m in zip(spec, M):
    f = feats(m)
    d = [k for k in f if f[k] != s[k]]
    if d: bad += 1; print(s["n"], d, len(m.split("\n")[0]))
print("mismatches", bad)

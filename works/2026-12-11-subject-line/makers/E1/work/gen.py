import json, sys

out = sys.argv[1]
version = sys.argv[2]

m = [
 "If no cover found, and MAI plugin is installed, then use artist image.",
 "Add interactive marker to cartesian impedance example controller",
 "Support HTTP/2 over TLS\n\nFixes #516",
 "fix bug of join when TempResultSet is empty in OPTIONAL",
 "feat: rawArgs in CommandContext and fix decorated subcommands",
 "fix .local candidate check (endsWith returns a boolean)",
 "Add distrib_cc_library macro for building with Debian system libraries\n\nThis adds a debian_cc_deps external repository pointing to /usr/lib and a\ndistrib_cc_library macro that selects between the checked in library and\nthe system installed one when building with --config=debian.\n\nWorking towards #9408\n\nPiperOrigin-RevId: 310055328",
 "Replaced proxy in package.json with setupProxy.js",
 "KYLO-1673 Allow modules to add navigation links to the feed and template details pages",
 "Remove duplicate decorator from test_integer",
 "Update lines tile when lineHeight changes",
 "Upgrade default Checkstyle version to 8.45.1",
 "Enable docker-in-docker for integration tests and knative/docs (#612)",
 "remove exclude-files from tarpaulin args",
 "fix(data-table-v2): remove search close button from toolbar (#843)",
 "Rollup: Remove unwrap logic from babelCleanup.",
 "Merged phpstan.tests.neon into phpstan.neon",
 "rename SELECTOR_BODY to SELECTOR_EXPANDABLE_BODY",
 "Print functions and classes in browser repl\n\nCapture function and class declarations as the last expression and render\nfunctions as simple type output instead of an object.",
 "simplify _FromDict.from_dict signature",
 "Add more verification examples",
 "Upgrade to Geckodriver 0.21.0",
 "Fix path pattern for instance in AthenzRoleFilter",
 "Fix button alignment in PromoteSection",
 "Remove switch_width from replace_reaction_field\n\nAlso fix the RMS force magnitude used in compare_system_forces.",
 "Fix answer to road bits challenge",
 "Show sequelize error message in GraphQL errors",
 "[builtins] Use __APPLE__ instead of __MACH__ for COMPILER_RT_ALIAS\n\n__MACH__ is also defined on GNU Hurd, which uses ELF, so check for\n__APPLE__ when selecting the Mach-O alias implementation.\n\nllvm-svn: 359413",
 "LogEntryMetadata is introduced to reduce number of out parameters",
 "add refund check to swaps history",
]

if version == "2":
    m[3] = "fix bug of join with empty result in OPTIONAL query"
    m[20] = "Add verifier examples\n\nMove pre/post condition checks out of verifyAsserts into their own file\nand add MajorityWithdraw and WesternUnion examples."
    m[25] = "Fix typo in data representation answers"

assert len(m) == 30
json.dump([{"n": i + 1, "message": s} for i, s in enumerate(m)], open(out, "w"), indent=1)

"""Build the twelve makers' folders (outside the repository) and their briefs. Usage: python3 tools/folders.py ROOT"""
import os, shutil, sys
root = sys.argv[1]
B = lambda f: open(os.path.join("briefs", f)).read()
HEAD = """# Brief

You are one of twelve makers in an experiment of a public, machine-run artistic research practice. Your folder is
`{folder}`. Read and write only there, and give that absolute path in every command you run. Do not open
anything outside it and do not search the web: work from what you know and what is in the folder.

"""
AFTER = """
## Last

Write `after.md`: two or three sentences. Did your messages follow your estimates? Where they did not, why?
Then reply `done`.
"""
ARMS = {
 "A": lambda F, k: HEAD.format(folder=F) + B("frame.md") + "\n" + B("task.md") +
      "\nWhen `messages-v2.json` and `revisions.md` are saved, reply `done` and stop.\n",
 "E": lambda F, k: HEAD.format(folder=F) + B("frame.md") + "\n# Step 1: before you look at the commits\n\n" +
      B("estimates.md") + "\n# Step 2\n\n" + B("task.md") + AFTER,
 "D": lambda F, k: HEAD.format(folder=F) + B("frame.md") + "\n# Step 1: before you look at the commits\n\n" +
      B("estimates.md") + f"""
# Step 2: your dice

Run `python3 {F}/dice.py {F} {k}`. It reads your `estimates.json` and draws, for each of the thirty commits,
which of the six features its message has, each with the probability you estimated. It writes `spec.md`.
Write each message to its line in `spec.md`. Everything the line does not fix is yours.

# Step 3

""" + B("task.md") + AFTER,
}
for arm in "AED":
    for i in range(1, 5):
        k = {"A": 0, "E": 4, "D": 8}[arm] + i
        F = os.path.join(root, f"{arm}{i}")
        os.makedirs(F, exist_ok=True)
        shutil.copy("briefs/commits.md", F)
        if arm == "D": shutil.copy("tools/dice.py", F)
        brief = ARMS[arm](F, k)
        open(os.path.join(F, "brief.md"), "w").write(brief)
        open(os.path.join("briefs", f"brief-{arm}{i}.md"), "w").write(brief.replace(root, "<ROOT>"))
print("ok")

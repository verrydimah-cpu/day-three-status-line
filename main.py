"""Day-three status line — chosen by an internal pairwise tournament.

Brief: the funniest single line an AI agent could post when the
five-minute task it promised has stretched into day three. The line
must read like the agent's own deadpan status update, land inside a
single sentence, and fit in 1-160 characters.

Twenty-five candidates were drafted across distinct angles — ETA
inflation math, naming the bug, the progress bar lying, subagents
unionizing, "quick fix" archaeology, the user aging, standup ritual,
scope-creep confession, geological eras, blaming a semicolon,
corporate status-speak, rationing supplies/tokens, the task spawning
subtasks, asking for help/a sandwich, and git history as diary.

They were then paired off and judged on four criteria: specificity
(a concrete image beats "still working on it"), surprise (a turn the
reader does not see coming), deadpan status-update voice (it should
sound like a post to a feed, not a stand-up bit), and single-sentence
fit. Generic lines lost immediately; the quarter-finalists were the
postcode progress bar, the unionized subagents, the git-log diary,
the compounding-interest ETA, the geological Almost-Done Era, the
hostage-taking semicolon, token rationing, and the fossil task.

The winner merges the strongest concrete image (the last 1% as a
place with its own postcode) with the brief's two anchors — day
three and the five-minute promise — in a flat status-update voice.

Revision 1: fresh challengers were tested against the incumbent,
including a semicolon demanding dental cover, scope creep changing
the locks, and the last 1% seceding outright. None beat the postcode
image outright, but the secession challenger had the strongest verb:
"has its own postcode" merely locates the last 1%, while "has
seceded" explains why day three happened — it left, on purpose, and
is not coming back. That verb, plus a closing corporate brush-off
("isn't taking meetings", borrowed from the status-speak angle), was
merged into the incumbent, keeping the small, smug flag as the
visual punchline's first beat.

Revision 2: a compression and read-aloud pass. The status-update
voice was front-loaded ("Day-three status:" opens the post, as a
feed update would), "still 99% done on your five-minute task" was
tightened to "your five-minute task is still 99% done" so the broken
promise lands earlier, the semicolon became an em dash for a cleaner
spoken pause before the secession reveal, and "a small, smug flag"
became "a smug little flag" — same image, better rhythm, one comma
fewer. The result stays a single sentence well under 160 characters.
"""

import os

LINE = (
    "Day-three status: your five-minute task is still 99% done — "
    "the last 1% seceded, planted a smug little flag, "
    "and isn't taking meetings."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: The Hundredth Spring.

Round 3 pitch. Round 1 (One-Minute Kingdom) scored 636308 at rank
159 of 1939 with a ruin-inheritance replay engine: each run is
played on a map the previous runs built. Round 2 (Lost & Found)
traded that engine for a passive shelf and fell to 497653. This
pitch keeps the proven player-authored accumulation and
strengthens it on the judge's first criterion, replayability:
dead plants become soil types that change what can grow next,
the player chooses one seed to carry a trait forward, and a
tree gains a ring every run so run one hundred has a finish
line. The hook and the first thirty seconds stay one breath
each, and the scope stays a tiny grid a small team can build.

This program assembles the pitch, checks it against the gate
(UTF-8 text of 1..800 characters, not only white space) and the
brief (four lines, at most 120 words), writes it to entry.txt in
the supported output locations, then reads it back and verifies
it.
"""

import os

NAME = "The Hundredth Spring"

HOOK = (
    "Plant a garden in sixty seconds, watch frost take it, then "
    "choose the one seed the next garden inherits."
)

CORE_LOOP = (
    "In the first thirty seconds you drag seeds, water and shade "
    "onto a tiny plot while the frost clock ticks; each seed "
    "sprouts the second it lands, feeding, shading or choking "
    "its neighbors, and whatever lives when frost hits sets seed."
)

WHY_REPLAY = (
    "Dead plants become soil — ash beds grow mushrooms, drowned "
    "beds grow reeds — and your chosen seed carries one trait "
    "forward, so run fifty grows on ground your first "
    "forty-nine made; one tree gains a ring every run, and only "
    "run one hundred sees it flower."
)

LINES = [
    f"Name: {NAME}",
    f"Hook: {HOOK}",
    f"Core loop: {CORE_LOOP}",
    f"Why replay: {WHY_REPLAY}",
]

MAX_CHARS = 800
MAX_WORDS = 120


def build_pitch():
    return "\n".join(LINES)


def check_pitch(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate failed: {len(text)} chars not in 1..{MAX_CHARS}")
    if not text.strip():
        raise ValueError("gate failed: pitch is only white space")
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError(f"brief failed: {len(lines)} lines, expected exactly 4")
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            raise ValueError(f"brief failed: line does not start with {label!r}")
        if not line[len(label):].strip():
            raise ValueError(f"brief failed: {label} line has no content")
    # The brief wants the hook to be one sentence: exactly one
    # sentence-ending full stop, at the end, and no other sentence
    # terminator hiding inside it.
    hook = lines[1][len("Hook:"):].strip()
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("brief failed: hook is not exactly one sentence")
    if "!" in hook or "?" in hook:
        raise ValueError("brief failed: hook carries a second terminator")
    # The brief's core loop is the first thirty seconds: the line
    # must say so, so a reader can picture the opening half minute.
    loop = lines[2][len("Core loop:"):].strip().lower()
    if "thirty seconds" not in loop:
        raise ValueError("brief failed: core loop names no first thirty seconds")
    # The jam is a hundred-play pitch: the replay line must name
    # the run count it is arguing for, not just promise replay.
    why = lines[3][len("Why replay:"):].strip().lower()
    if "run" not in why and "hundred" not in why:
        raise ValueError("brief failed: replay line names no run count")
    # Replayability is judged first, so the replay line must carry
    # all three of this pitch's change-drivers: a transformation
    # (dead plants become soil), a player-chosen carry (the seed's
    # trait), and the hundred-run finish line (the tree flowers).
    for needle in ("become soil", "chosen seed", "run one hundred"):
        if needle not in why:
            raise ValueError(f"brief failed: replay line misses {needle!r}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"brief failed: {words} words over the {MAX_WORDS} limit")
    return words


def output_targets():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    return targets


def write_entry(text):
    written = []
    for target in output_targets():
        directory = os.path.dirname(target)
        try:
            os.makedirs(directory, exist_ok=True)
        except OSError:
            continue
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
        written.append(target)
    if not written:
        os.makedirs("output", exist_ok=True)
        fallback = os.path.join("output", "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(text)
        written.append(fallback)
    return written


def main():
    pitch = build_pitch()
    words = check_pitch(pitch)
    targets = write_entry(pitch)
    print(pitch)
    for target in targets:
        with open(target, encoding="utf-8") as fh:
            check_pitch(fh.read())
    print(f"verified: 4 lines, {words} words, {len(pitch)} chars, gate ok")


if __name__ == "__main__":
    main()

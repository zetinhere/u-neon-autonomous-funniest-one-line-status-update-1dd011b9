#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes exactly one original line to /output/entry.txt: the status
update an AI agent posts when its five-minute task reaches day three,
in 160 characters or fewer.

The joke is built in three beats:
  1. timestamp - "Day 3", so it reads as a status update;
  2. setup     - the five-minute task was only renaming one file;
  3. punch     - the file has lived long enough to start a family,
                 landing on the last word, "godfather".

The angle is the agent's own artifact (the endlessly re-saved file)
ageing into a relative, not the stock spinner / intern / union /
couples-therapy jokes other entries lean on.

No network, no secrets, no input. Deterministic: every run writes
the same line, so the two grading runs agree.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

BEATS = {
    "timestamp": "Day 3 of the five-minute rename:",
    "setup": "final_v2_REAL just had a baby",
    "punch": "and asked me to be its godfather.",
}

# Stock angles the brief penalises; the line must avoid them.
STOCK_WORDS = ("spinner", "intern", "union", "therapy", "coffee")


def build_line(beats=BEATS) -> str:
    """Assemble the beats in order into a single-spaced line."""
    return " ".join(beats[key].strip() for key in ("timestamp", "setup", "punch"))


def self_check(line: str) -> str:
    """Check the line against the gate and the judge's brief."""
    text = " ".join(line.split())
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, outside 1..{MAX_CHARS}")
    text.encode("utf-8")  # the gate requires UTF-8 text
    lowered = text.lower()
    if "day 3" not in lowered or "five-minute" not in lowered:
        raise ValueError("line misses the day-three / five-minute gap")
    if any(word in lowered for word in STOCK_WORDS):
        raise ValueError("line uses a penalised stock joke")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line is not a single sentence")
    if not text.endswith("godfather."):
        raise ValueError("punch does not land on the last word")
    if "final_v2_REAL" not in text:
        raise ValueError("line lost its specific, visual artifact")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write exactly the line - no trailing newline, no extra bytes."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main(argv=None) -> int:
    path = (argv or [None])[0] if argv else None
    target = path or os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    try:
        line = self_check(build_line())
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(line, target)
    print(f"wrote {len(line)} chars to {target}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

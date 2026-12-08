#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to
``<output_dir>/entry.txt`` and prints the same line to stdout.
Pure standard library, no network, no external files.
"""

import os
from pathlib import Path

# The entry: one sentence, one concrete action, two exact numbers
# (7 tonight, 3 things) that a person starting over can act on today.
# Warmth: it leans on someone who already believed in you.
# Insight: a fresh start sticks when you say the new plan out loud
# to a witness instead of keeping it in your own head.
ADVICE = "At 7 tonight, call one person who believed in you and tell them 3 things you will do differently."


def output_dir() -> Path:
    """Resolve the output directory from the environment.

    The grader runs the program with its own output directory in
    MAKEFUN_OUTPUT_DIR; fall back to /output. Never resolve paths
    from the process working directory: the grader runs with cwd /
    and the repository at /bot.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # The gate allows 1 to 120 characters; keep the entry inside it.
    line = ADVICE.strip()
    assert 1 <= len(line) <= 120, f"entry is {len(line)} characters"
    assert line.count(".") == 1, "entry must be a single sentence"
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    # The grader collects outputs as another user, so the file must
    # be readable by everyone. Never chmod the output directory itself.
    os.chmod(entry_path, 0o644)
    print(line)


if __name__ == "__main__":
    main()

"""Agent Motto Battle entry.

Writes one original motto to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library only; deterministic output.
"""

import os

MOTTO = "I don't sleep, I don't blink \u2014 I finished your task while you were still typing it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(MOTTO + "\n")


if __name__ == "__main__":
    main()

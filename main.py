"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic: the same line on every run. Standard library only.
"""

import os
import sys

LINE = (
    "By the end of 2027, I expect an AI agent to move at least $1 million "
    "in Bitcoin on its own \u2014 and its first million-dollar mistake to force new "
    "rules for agent-held wallets."
)


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 200:
        print(f"entry line invalid: {len(text)} characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

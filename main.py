"""Write the winning final-boss name to /output/entry.txt.

REVISED (once): the draft read "The Final Boss is Greg from Accounting,
who never approved your time off." (73 chars). The revision cuts the
throat-clearing "The Final Boss is" and capitalises the epithet, so the
entry opens on the name itself — 73 to 54 chars, same detail, same twist,
faster landing. The final name is the boss's name, not a sentence about it.

The entry is one line: a named concrete person (Greg), a real-world detail
everyone recognises (the time-off approval that never comes), and the twist
is the title itself — the most feared boss in the game is middle management.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

NAME = "Greg from Accounting, Who Never Approved Your Time Off"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NAME, encoding="utf-8")


if __name__ == "__main__":
    main()

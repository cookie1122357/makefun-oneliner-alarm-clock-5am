"""make.fun entry for Your Alarm Clock Has Something to Say.

The program writes the alarm clock's own one-line message to its owner
at 5 AM, into entry.txt for the judge to read.
"""

import os

ENTRY = "It's 5 AM. I stayed awake all night so you could sleep — you're welcome. Now get up before I unionize."

LIMIT = 200


def run():
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, f"entry must be 1-{LIMIT} characters, got {len(line)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    run()

# The judge only ever reads entry.txt; nothing else in this repo is scored.

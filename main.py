#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single original one-sentence monologue in the voice of a rice
cooker that has watched its owner for years to /output/entry.txt. The
entry is plain UTF-8 text, one line, under the 140-character cap.
"""

import os

ENTRY = (
    "You burned the rice once, scraped my blackened bottom, "
    "blamed the pot, and I've cooked it perfectly ever since, "
    "purely out of spite."
)


def main() -> None:
    # Gate mirror: the sealed scorer requires UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly instead of
    # writing an entry that can never be judged.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        raise SystemExit(f"entry violates the gate: {len(ENTRY)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

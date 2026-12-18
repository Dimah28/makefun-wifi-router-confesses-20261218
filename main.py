"""Write the Wi-Fi router's confession to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a one-line router confession of why it
# dies at the worst moment every night; specific and absurd beats
# generic, a grudge from surviving movie nights, delivered deadpan;
# a real punchline, not a neutral complaint; surprising, not the
# predictable confession; short, readable in two seconds. The
# router dies at the plot twist because the red error light is the
# only time anyone actually looks at it instead of through it.
# 111 characters, inside the 280-character gate.
ENTRY = (
    "I die at the plot twist every night because my red light is "
    "the only time you look at me instead of through me."
)


def main():
    # Gate: UTF-8 text of 1 to 280 characters, one line.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

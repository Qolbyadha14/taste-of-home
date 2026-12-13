#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

The line is built to the published judge criteria, in order:
1. It names a dish (Mum's bubur ayam) and one trick (simmering
   the rice in gingery chicken stock until it collapses).
2. It reads mouth-watering: silk-soft porridge, crisp shallots,
   shredded chicken.
3. It lands a smile in the final clause: Dad calls it medicine,
   then asks for a second dose — the humour grows out of the
   cooking rather than sitting bolted on.
4. The trick is one concrete, doable move, not vague advice.
5. It sounds like one natural utterance at the family table.
"""

import os
import sys

ENTRY = (
    "Mum's bubur ayam: simmer the rice in gingery chicken stock "
    "until it collapses into silk, crown it with crisp shallots "
    "and shredded chicken; Dad calls it medicine, then asks for "
    "a second dose."
)

MAX_CHARS = 200


def validate(text):
    """Check the gate locally: 1-200 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criterion 1: a named dish and one concrete trick.
    if "bubur ayam" not in text:
        raise ValueError("entry must name the dish")
    if "simmer the rice in gingery chicken stock" not in text:
        raise ValueError("entry must name the one trick")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

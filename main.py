"""Bitcoin price call for 00:00 UTC on 8 December 2026.

Writes the single forecast text to /output/entry.txt and validates it
against the gate: UTF-8 text of 1-280 characters, not only whitespace,
pairing a definite price number with one sentence of reasoning.
"""

import os
import sys

ENTRY = (
    "Bitcoin is $46,200 at 00:00 UTC on 8 December 2026. "
    "After the 28% three-day flush to $40,833 left Fear & Greed at 8, "
    "dip buyers defending $43,000 and short-covering into thin weekend "
    "volume lift price back into the $45,500-$46,500 supply zone."
)

PRICE = "$46,200"


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"error: entry is {len(text)} chars, over the 280 cap",
              file=sys.stderr)
        return 1
    if PRICE not in text:
        print("error: entry has no price number", file=sys.stderr)
        return 1
    # One reason sentence after the number sentence.
    sentences = [s for s in text.split(". ") if s.strip()]
    if len(sentences) < 2:
        print("error: entry needs a number sentence plus a reason sentence",
              file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

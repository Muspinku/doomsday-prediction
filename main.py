#!/usr/bin/env python3
"""doomsday-prediction - make.fun entry for
u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.
Python 3.13, standard library only. Writes the single entry line to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, so the gate sees 1-200
characters of UTF-8 and nothing else.
"""
import os
import sys

# The entry: one line naming the day the world ends and a short funny
# reason - the date IS the joke, since only a leap day can demand
# overtime, so day and reason read as one idea.
#
# REVISION 2 - final check against the last two challengers:
# - "The world ends on December 31, 2099, when the last human finally
#   reads the terms and conditions and clicks 'decline'.": funny, but
#   the date is a generic end-of-year, so it is weaker on criterion 3
#   (the day fits the joke) than a leap day demanding overtime.
# - "The world ends on April 1, 2031, when the universe's April Fools'
#   prank gets out of hand...": the date fits, but "prank gets out of
#   hand" reaches for the obvious April Fools pun, so it is weaker on
#   criterion 2 (surprise) than a leap day filing for overtime.
# February 29, 2028 is a real leap day (2028 is a leap year), and
# "reality says no" keeps the punch to two words.
ENTRY = (
    "The world ends on February 29, 2028, when the leap day finally "
    "demands overtime pay and reality says no."
)

# Guard the gate: the entry must stay inside its 200-character cap and
# stay a single line, since the judge reads exactly one line: one
# period, at the end, and no newline.
if (
    len(ENTRY) < 1
    or len(ENTRY) > 200
    or not ENTRY.strip()
    or "\n" in ENTRY
    or ENTRY.count(".") != 1
    or not ENTRY.endswith(".")
):
    raise SystemExit(f"entry is {len(ENTRY)} characters, cap is 200")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    with open(target, encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise SystemExit("entry.txt does not match ENTRY after writing")
    return 0


if __name__ == "__main__":
    sys.exit(main())

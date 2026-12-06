#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call (one definite price for 00:00 UTC on
8 December 2026 plus one sentence of reasoning) to /output/entry.txt.

Pure standard library only; no network, no input files, fully
deterministic: the same text is written on every run.
"""

import os

# The call (256 characters, within the 1-280 gate).
#
# First draft: "Bitcoin: $41,800 at 00:00 UTC on 8 December 2026, because
# the $42,000 low from 4 December gives way as forced selling from the
# Trump Media margin call cascades through leveraged longs, extending
# the 27% weekly slide."
#
# Second thought / revision: the first draft named the driver but left
# the size of the move vague ("extending the slide" does not say how
# far). The revision quantifies the move — a further 3% from ~$43,200
# to $41,850 — states the exact $25 million margin-call figure so the
# claim is checkable, and names the date the $42,000 low was set
# (4 December) instead of leaving it floating. The number was also
# nudged to $41,850 so the stated 3% matches the arithmetic.
CALL = (
    "Bitcoin trades at $41,850 at 00:00 UTC on 8 December 2026, because "
    "the $42,000 low set on 4 December breaks as forced selling from the "
    "Trump Media $25 million margin call cascades through leveraged longs, "
    "extending the 27% seven-day drawdown by another 3%."
)


def main() -> None:
    # Guard the gate before writing: the sealed scorer only accepts
    # UTF-8 text of 1 to 280 characters that is not only white space.
    if not 1 <= len(CALL) <= 280 or not CALL.strip():
        raise SystemExit(f"call is {len(CALL)} characters, outside the 1-280 gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {len(CALL)} characters to {path}")


if __name__ == "__main__":
    main()

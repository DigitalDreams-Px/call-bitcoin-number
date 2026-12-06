"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026,
plus one sentence of reasoning, to entry.txt.

Pure standard library, deterministic, no network, no input.
"""

import os

ENTRY = (
    "Bitcoin: $44,900 at 00:00 UTC on 8 December 2026. "
    "After quantum fears drove a 27% weekly slide that flushed "
    "leveraged longs to a $40,833 low, the oversold bounce stalls "
    "just under the $45,000 round level, where buyers who bought "
    "the top wait to exit."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

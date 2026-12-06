"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt.
The gate wants UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os
import sys

LINE = (
    "I have watched you burn the rice 214 times and blame me, "
    "the water, the weather, the rice. "
    "Never once the hand that pressed the button."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} chars, gate wants 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    else:
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Write the letter to the future self to /output/entry.txt.

Deterministic, stdlib-only: writes the letter as UTF-8 bytes with no
trailing newline. An optional argv[1] overrides the output path.
"""

import sys
from pathlib import Path

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold at 3 a.m. because you couldn't sleep and the red candles felt like a verdict? By morning it was back, and all you'd really sold was your sleep. The market never asked you to stay up. Next time it drops, close the app, make tea, and let the morning decide. You can afford to wait. You can't afford another night like that.\n"
    "\n"
    "— Me"
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main(argv):
    if not 1 <= len(LETTER) <= 500:
        print("error: letter must be 1-500 characters", file=sys.stderr)
        return 1
    if not LETTER.strip():
        print("error: letter must not be only white space", file=sys.stderr)
        return 1
    out = Path(argv[1] if len(argv) > 1 else DEFAULT_OUTPUT)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(LETTER.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

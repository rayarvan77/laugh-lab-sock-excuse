#!/usr/bin/env python3
"""One-Liner Laugh Lab — the robot vacuum's excuse.

The prompt asks for the excuse a robot vacuum gives after eating a
sock. The joke turns on one reframing: the vacuum did not eat the
sock, it adopted it — and the sock now lives under the couch, paying
rent in lint. The vacuum is proud of the arrangement, not sorry.

Run with `python3 main.py`: the line is printed to standard output
and also written to /output/entry.txt when that directory is available
(the grader reads the file; locally the write is best-effort).
"""

import os

LINE = (
    "I didn't eat your sock. I adopted it. "
    "It lives under the couch now and pays rent in lint."
)


def main() -> None:
    # The brief caps the line at 200 characters; refuse to emit a
    # longer line rather than silently entering an invalid one. The
    # line is 89 characters, so this guard never fires in practice —
    # it is here so a future edit cannot break the gate unnoticed.
    assert len(LINE) <= 200, f"entry line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # No writable /output here (for example on a local machine);
        # the printed line above is still the entry.
        pass


if __name__ == "__main__":
    main()

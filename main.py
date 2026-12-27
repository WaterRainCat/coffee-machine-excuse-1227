#!/usr/bin/env python3
"""Write the coffee machine's one-line Monday excuse to the output directory.

The line is fixed so two grading runs produce byte-identical output.
It is inside the 160-character gate: the machine, in its own deadpan
voice, blames beans that unionized over the weekend, a grinder still
negotiating, and pressure that will not cross the picket line.
"""
import os

LINE = (
    "Sorry for the slow drip: it's Monday, my beans unionized over "
    "the weekend, the grinder's still negotiating, and my pressure "
    "won't cross the picket line."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

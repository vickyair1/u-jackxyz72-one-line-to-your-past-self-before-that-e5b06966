"""One Line to Your Past Self Before That Trade.

Writes exactly one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), prints it to stdout, and validates it first:
UTF-8 round-trip, 1-280 characters, not only whitespace, and
no newline characters anywhere (one line, no trailing newline).
"""

import os
import sys
from pathlib import Path


def build_line() -> str:
    # The moment: a finger over the long button. The motive named
    # out loud (winning back a small lunch loss), the self-deception
    # quoted back ('quick scalp'), the future outcome in numbers
    # ($180 becomes $2,400 gone by 3 a.m.), and a mundane exit
    # past self can actually take: go eat dinner instead.
    return (
        "Past me, don't click long: you're not trading BTC, "
        "you're trying to win back the $180 you lost at lunch, "
        "and this 20x 'quick scalp' is how $180 becomes $2,400 "
        "gone by 3 a.m.; go eat dinner instead."
    )


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line (no newline characters)")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line does not round-trip through UTF-8")


def main() -> int:
    line = build_line()
    validate(line)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(line.encode("utf-8"))

    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

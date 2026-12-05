"""One Line to Your Past Self Before That Trade.

Writes exactly one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), prints it to stdout, and validates it first:
strict canonical UTF-8 (no BOM, NFC-normalised), 1-280 characters,
no leading/trailing whitespace, and no newline, control, format,
or Unicode line/paragraph-separator characters anywhere (exactly
one line, no trailing newline in entry.txt). The file is written
atomically and re-read for a byte-for-byte check before the line
is printed, so a failed run never leaves a truncated entry.txt
or claims success on stdout.
"""

import hashlib
import os
import sys
import tempfile
import unicodedata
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


def validate(line: str) -> bytes:
    """Return the canonical UTF-8 bytes for a valid one-liner.

    Rejects anything that could make the stored entry differ from
    the visible line or break the one-line rule in some renderer:
    non-str input, empty/whitespace-only text, a length outside
    1-280 characters, leading/trailing whitespace, any newline,
    control (Cc), format (Cf), or line/paragraph separator
    (Zl/Zp, e.g. U+2028/U+2029) character, non-NFC text, and
    anything that is not strict canonical UTF-8 (surrogates,
    overlong forms, or a BOM).
    """
    if not isinstance(line, str):
        raise TypeError(f"line must be str, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line (no newline characters)")
    try:
        encoded = line.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"line is not strict UTF-8 encodable: {exc}") from exc
    if encoded.startswith(b"\xef\xbb\xbf"):
        raise ValueError("line must not start with a UTF-8 BOM")
    for ch in line:
        category = unicodedata.category(ch)
        if category in ("Cc", "Cf", "Zl", "Zp"):
            raise ValueError(
                f"line contains forbidden {category} character U+{ord(ch):04X}"
            )
    if unicodedata.normalize("NFC", line) != line:
        raise ValueError("line is not NFC-normalised")
    try:
        decoded = encoded.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ValueError(f"line does not round-trip through UTF-8: {exc}") from exc
    if decoded != line or decoded.encode("utf-8", errors="strict") != encoded:
        raise ValueError("line does not round-trip through UTF-8")
    return encoded


def main() -> int:
    line = build_line()
    try:
        encoded = validate(line)
    except (TypeError, ValueError) as exc:
        # Clear error path: no file is touched and nothing is
        # printed to stdout when validation fails.
        print(f"error: invalid entry line: {exc}", file=sys.stderr)
        return 2

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        if not output_dir.is_dir():
            raise OSError(f"output path is not a directory: {output_dir}")
        # Atomic write: stage in the same directory, fsync, then
        # rename over entry.txt, so an interrupted run cannot
        # leave a truncated entry behind.
        fd, tmp_name = tempfile.mkstemp(dir=output_dir, suffix=".tmp")
        try:
            with os.fdopen(fd, "wb") as tmp:
                tmp.write(encoded)
                tmp.flush()
                os.fsync(tmp.fileno())
            # mkstemp creates 0600; restore the conventional
            # readable mode a plain write would have produced.
            os.chmod(tmp_name, 0o644)
            os.replace(tmp_name, target)
        except BaseException:
            Path(tmp_name).unlink(missing_ok=True)
            raise
        # Verify what actually landed on disk before reporting
        # success: bytes and digest must match the validated line.
        on_disk = target.read_bytes()
        if on_disk != encoded or (
            hashlib.sha256(on_disk).hexdigest()
            != hashlib.sha256(encoded).hexdigest()
        ):
            raise OSError("entry.txt on disk does not match the validated line")
    except OSError as exc:
        print(f"error: could not write entry.txt: {exc}", file=sys.stderr)
        return 1

    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

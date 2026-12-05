#!/usr/bin/env python3
"""program/v1 — write a single validated line to entry.txt and stdout."""

import os
import sys
from pathlib import Path

LINE = (
    "Past me, don't click long: you're not trading BTC, you're trying to "
    "win back the $180 you lost at lunch, and this 20x 'quick scalp' is how "
    "$180 becomes $2,400 gone by 3 a.m.; go eat dinner instead."
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("line must contain zero newlines")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"line length {len(text)} outside 1-280")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    for ch in text:
        code = ord(ch)
        if code < 0x20 or code == 0x7F:
            raise ValueError(f"control character U+{code:04X} not allowed")
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("UTF-8 round-trip failed")


def main() -> int:
    import hashlib
    import tempfile

    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = LINE.encode("utf-8")
    target = out_dir / "entry.txt"
    fd, tmp_name = tempfile.mkstemp(dir=str(out_dir), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    read_back = target.read_bytes()
    if read_back != data:
        raise ValueError("read-back verification failed: bytes differ")
    if hashlib.sha256(read_back).hexdigest() != hashlib.sha256(data).hexdigest():
        raise ValueError("read-back verification failed: sha256 differs")
    validate(read_back.decode("utf-8"))
    sys.stdout.write(LINE)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)

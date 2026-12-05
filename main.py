#!/usr/bin/env python3
"""Write one past-self warning line to entry.txt.

The bounty asks for exactly one line of text, addressed to the writer's
past self in the seconds before one specific regretted trade. This
program holds that line as a constant, checks it against the gate
(UTF-8 text of 1 to 280 characters, not only whitespace, one line),
writes it to entry.txt in the output directory, and prints it.
"""

import os
import sys
import tempfile
from pathlib import Path

# The entry: past self is stopped at the click by a pictured future
# fact -- the search he will be typing six hours later -- rather than
# by a price prediction he could argue with.
ENTRY_LINE = (
    "Stop, past me: in 6 hours you'll be googling 'how to tell your "
    "partner you lost the deposit'; this 20x BTC long you're about to "
    "click is why. Close it. Keep the deposit."
)

MAX_CHARS = 280


def check_line(text):
    """Raise ValueError unless text satisfies the one-line gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; the gate allows at most %d"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry contains a control character")
    # Round-trip through UTF-8 so a malformed string fails here,
    # before anything is written.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 text")


def write_entry(text, out_dir):
    """Write text to out_dir/entry.txt with mode 0644; return the path."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = text.encode("utf-8")
    # Write atomically: stage the payload in a temp file in the same
    # directory, fsync it, set mode 0644 there, then os.replace it
    # onto the target. A plain write truncates entry.txt first, so a
    # crash mid-write would leave a truncated entry behind, and a
    # chmod after the write leaves a window where the file carries
    # the umask mode (0600 under a strict umask) -- unreadable to the
    # grader, which reads the file as another user, and wrong for
    # good if the crash lands in that window. Staging + replace
    # means the target is always either the old complete file or the
    # new complete file, already at 0644.
    fd, tmp_name = tempfile.mkstemp(prefix=".entry-", dir=str(out_dir))
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise
    # Persist the rename itself; best-effort, since some filesystems
    # reject directory fsync and the file content is already durable.
    try:
        dir_fd = os.open(str(out_dir), os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except OSError:
        pass
    mode = target.stat().st_mode & 0o777
    if mode != 0o644:
        raise OSError("entry.txt mode is %o, expected 644" % mode)
    if target.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match the entry")
    return target


def main():
    check_line(ENTRY_LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(ENTRY_LINE, out_dir)
    sys.stdout.write(ENTRY_LINE)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)

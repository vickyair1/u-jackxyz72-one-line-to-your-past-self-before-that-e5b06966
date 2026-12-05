import os
import sys
import tempfile
import unicodedata

TEXT = "Past me, don't click long: you're not trading BTC, you're trying to win back the $180 you lost at lunch, and this 20x 'quick scalp' is how $180 becomes $2,400 gone by 3 a.m.; go eat dinner instead."


def validate(text):
    """Return the UTF-8 bytes for text, or raise ValueError with a reason."""
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"text is not encodable as UTF-8: {exc}") from exc
    if encoded.decode("utf-8") != text:
        raise ValueError("text does not round-trip through UTF-8")
    if not 1 <= len(text) <= 280:
        raise ValueError("text must be between 1 and 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("text must contain zero newline characters")
    if text != text.strip():
        raise ValueError("text must not have leading or trailing whitespace")
    for char in text:
        if unicodedata.category(char) == "Cc" or ord(char) == 0x7F:
            raise ValueError(
                f"text must not contain control characters (found U+{ord(char):04X})"
            )
    return encoded


def write_atomically(output_path, data):
    """Write data via a temp file in the same directory, then replace."""
    output_dir = os.path.dirname(output_path) or "."
    fd, tmp_path = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise


def verify_readback(output_path, expected):
    """Re-read the written file and confirm it matches the expected bytes."""
    with open(output_path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("read-back verification failed: file contents differ")
    if b"\n" in actual or b"\r" in actual:
        raise ValueError("read-back verification failed: newline found in file")
    if actual.decode("utf-8") != TEXT:
        raise ValueError("read-back verification failed: decoded text differs")


def main():
    try:
        data = validate(TEXT)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
        write_atomically(output_path, data)
        verify_readback(output_path, data)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

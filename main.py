"""Write one excuse for forgetting a password again.

The line stays inside the competition gate: a single line of
1-140 characters of UTF-8 text, written to entry.txt in the
output directory with mode 0644. Standard library only.
"""

import os
import sys

LINE = (
    "Locked out again: my ex set this password in 2019; I'd rather lose "
    "six years of photos than text her 'hey, quick question.'"
)
MAX_CHARS = 140


def validate(line):
    """Refuse to write anything the gate would reject."""
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1-%d characters" % MAX_CHARS)
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def write_entry(line, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (line + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)
    # os.open's mode is masked by umask; pin the judged file to 0644
    # so the grader can always read it back.
    os.chmod(path, 0o644)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(validate(LINE), out_dir)
    except (OSError, ValueError) as exc:
        print("failed to write entry: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

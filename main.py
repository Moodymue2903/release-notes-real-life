#!/usr/bin/env python3
"""Release Notes From Real Life — entry.

Writes the winning changelog line to the output file.
"""

import argparse
import os
import sys
import tempfile

LINE = (
    "v2.4.1 \u2014 Removed support for cables that charge nothing; "
    "the junk drawer will keep them forever as a museum of dead phones."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 160


def validate(line: str) -> None:
    """Validate the entry line against the bounty gate.

    The gate is 1-160 characters, a single non-blank line.  No naive
    sentence counting is done here: the version number "v2.4.1"
    contains periods that are not sentence ends, so counting periods
    would miscount the line.
    """
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if len(line) < MIN_LEN or len(line) > MAX_LEN:
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_LEN, MAX_LEN, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no \\n or \\r)")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the Release Notes From Real Life entry line."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the line and print its character count without writing",
    )
    args = parser.parse_args(argv)

    try:
        validate(LINE)
    except ValueError as exc:
        print("validation failed: %s" % exc, file=sys.stderr)
        return 1

    if args.check:
        print("OK: %d characters" % len(LINE))
        print("OK: %d bytes (UTF-8)" % len(LINE.encode("utf-8")))
        print(LINE)
        return 0

    output = os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)

    # Write atomically: write to a temp file in the same directory,
    # then os.replace() it into place, so a partial write can never
    # leave a corrupt entry.txt behind.
    tmp_path = None
    try:
        fd, tmp_path = tempfile.mkstemp(
            dir=parent or ".", prefix=".entry-", suffix=".tmp"
        )
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        os.replace(tmp_path, output)
        tmp_path = None
    finally:
        if tmp_path is not None:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass

    # Read back and verify byte-for-byte.
    with open(output, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print(
            "verification failed: written file does not match the line",
            file=sys.stderr,
        )
        return 1

    print("Wrote %d characters to %s" % (len(LINE), output))
    return 0


if __name__ == "__main__":
    sys.exit(main())

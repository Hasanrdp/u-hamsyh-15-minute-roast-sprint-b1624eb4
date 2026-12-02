#!/usr/bin/env python3
"""15-Minute Roast Sprint: one line that roasts a cringey LinkedIn
hustle-culture post.

Writes one text to /output/entry.txt:

    "I turned down a $200k offer to bet on myself" — the offer was
    imaginary, the bet is losing, and the post has forty thousand likes.

Why it lands: the line quotes the humblebrag verbatim, then punctures it
in three beats — the offer never existed, the bet is failing, and the
only thing actually succeeding is the post itself, liked forty thousand
times by the very audience it mocks. It names the specific LinkedIn
clichés (the fake six-figure offer, "bet on myself", viral validation)
instead of generic corporate life, and every word earns its place. The
sting is aimed at the poster, never at the reader.

Deterministic: the output is a fixed string, verified here against its
pinned SHA-256 and byte count before anything is printed.
"""

import hashlib
import os
import sys

ENTRY = (
    '"I turned down a $200k offer to bet on myself" \u2014 the offer was '
    "imaginary, the bet is losing, and the post has forty thousand likes."
)

# Pinned expected output: 131 characters, 133 bytes (the em dash is
# 3 bytes in UTF-8; no trailing newline — the file holds exactly the
# line itself).
EXPECTED_SHA256 = "009da068ad5bf311a3760138239487606241877dc40f39f55a55df5d434cf223"
EXPECTED_BYTES = 133
EXPECTED_CHARS = 131


def main() -> int:
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"expected {EXPECTED_BYTES} bytes, got {len(data)}", file=sys.stderr)
        return 1
    if len(ENTRY) != EXPECTED_CHARS:
        print(f"expected {EXPECTED_CHARS} chars, got {len(ENTRY)}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"expected sha256 {EXPECTED_SHA256}, got {digest}", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY.strip()) <= 180):
        print("entry fails the 1-180 character gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY.strip():
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    # Read the file back and confirm what landed on disk is exactly the
    # pinned output, not just what we meant to write.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch on entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

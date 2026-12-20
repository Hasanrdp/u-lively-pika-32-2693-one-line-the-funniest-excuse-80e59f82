#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line: The Funniest Excuse for
Calling in Sick" (u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82).

Writes one sick-day excuse line, at most 160 characters, to
/output/entry.txt. Deterministic: same text on every run, no network,
no randomness, standard library only.
"""

import hashlib
import os

LINE = (
    "I have to stay home: my medicine's warning label is longer than "
    "our employee handbook, and chapter three says 'do not operate a job.'"
)

OUTPUT_PATH = "/output/entry.txt"

# Pinned from a verified local run: the exact bytes this program must
# write, so a changed line fails loudly instead of grading wrong.
EXPECTED_BYTES = 133
EXPECTED_SHA256 = "ffd14ee84ec92675280603a8bd4bfe616ba37140fc986e99bdef1acdc1992063"


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-160")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-blank line")
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"line sha256 {digest} != pinned {EXPECTED_SHA256}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back of /output/entry.txt does not match the line")


if __name__ == "__main__":
    main()

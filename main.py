#!/usr/bin/env python3
"""Log timing extractor, rewritten dec21 in the submitting session.

Sums every took=<digits>ms value in the input and prints the total.
Reads /input/<id>.in files and writes /output/<id>.out files when
the input directory exists, otherwise uses stdin and stdout.
"""
import os
import re
import sys

TIMING_PATTERN = re.compile(rb"took=(\d{1,30})ms")  # capped digit run


def total_milliseconds(data: bytes) -> str:
    total = 0
    for found in TIMING_PATTERN.findall(data):
        total += int(found)
    return str(total) + "\n"


def process_files(names) -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join("/input", name), "rb") as handle:
            payload = handle.read()
        destination = os.path.join(output_dir, name[:-3] + ".out")
        with open(destination, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(total_milliseconds(payload))
        os.chmod(destination, 0o644)


def main() -> int:
    if os.path.isdir("/input"):
        names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
        if names:
            process_files(names)
            return 0
    sys.stdout.write(total_milliseconds(sys.stdin.buffer.read()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

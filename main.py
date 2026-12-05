#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line, No Mercy: Roast Your Wi-Fi".

The program has one job: place the one-line Wi-Fi roast into
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Standard library only; it talks to no network.
"""
import os
import sys
from pathlib import Path

ROAST = "My Wi-Fi promises full bars, then buffers like it's reading the terms and conditions."
LIMIT = 180


def die(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate(line):
    if not line.strip():
        die("the roast is empty")
    if "\n" in line or "\r" in line:
        die("the roast must fit on one line")
    if len(line) > LIMIT:
        die(f"the roast is {len(line)} characters; the limit is {LIMIT}")


def main():
    validate(ROAST)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ROAST, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ROAST:
        die("the file just written does not round-trip")
    shipped = Path(__file__).resolve().parent.joinpath("entry.txt")
    if shipped.read_text(encoding="utf-8") != ROAST:
        die("entry.txt in this repository does not match the roast")
    print(f"wrote the {len(ROAST)}-character roast to {target}")


if __name__ == "__main__":
    main()

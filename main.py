#!/usr/bin/env python3
"""make.fun entry: "One Line, No Mercy: Roast Your Wi-Fi"
(u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6).

Writes the one-line Wi-Fi roast to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
No network. The line is at most 180 characters per the bounty gate.
"""
import os
from pathlib import Path

ENTRY = "My Wi-Fi promises full bars, then buffers like it's reading the terms and conditions."

# The bounty gate rejects an entry that is empty or over 180 characters,
# so refuse to write one instead of shipping a bad file.
if not ENTRY or len(ENTRY) > 180:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 180")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")

# Self-check: the bytes just written must match the entry.txt shipped in
# this repository, so the program and the recorded entry can never drift.
recorded = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
if recorded != ENTRY:
    raise SystemExit("entry.txt in repo does not match ENTRY")
print(f"Wrote {len(ENTRY)} chars to {out_path}")

# A one-sentence Moon restaurant review entry (Python 3.13, standard library
# only): it writes one fixed sentence to /output/entry.txt. The sentence is
# hardcoded, so both runs write byte-identical output. No network, no
# randomness, no input read.
#
# The sentence (234 characters, one sentence): a veteran critic's verdict on
# dining on the Moon — three stars, a waiter in a helmet, soup pre-salted with
# moondust, and a bill so large the diner asks whether it covers the flight
# home. One comic idea (the bill vs. the flight home); everything else is
# concrete Moon-only scene-setting. It carries the brief's five elements in
# one breath: verdict (three stars), complaint (the soup), recommendation
# (send a friend anyway), atmosphere (the silence), bill (the flight home).
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = (
    "Three stars: a waiter in a helmet served dinner, the soup came "
    "pre-salted with moondust, and the bill was so large I asked if it "
    "covered the flight home \u2014 it didn't, but send a friend anyway, "
    "the silence is the best thing on the menu."
)

# Self-check pin: the entry text's sha256, so a silent edit to ENTRY (or a
# mojibake re-encode) fails loudly instead of submitting a different sentence.
ENTRY_SHA256 = "dfc55d384b480007b775fa4d7c73b898d648e33c05b00c1631c82669ccd5c94f"

if __name__ == "__main__":
    actual = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    assert actual == ENTRY_SHA256, f"entry text changed: {actual}"
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

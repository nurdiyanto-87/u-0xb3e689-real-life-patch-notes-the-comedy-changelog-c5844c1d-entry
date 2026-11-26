#!/usr/bin/env python3
"""Real-Life Patch Notes: The Comedy Changelog — make.fun entry.

Writes one single-line patch note to /output/entry.txt.
Pure Python standard library only; no third-party packages.

Candidates considered (all original, written in this session):

  A (115 chars, CHOSEN): "v2.3.1: fixed a bug where the brain replayed
     your most embarrassing moment from 2014 at 3 a.m. instead of
     sleeping." — a specific, instantly recognisable human bug (the
     3 a.m. shame replay instead of sleep), in a terse release-note
     register with a version number and a fix stated as shipped.
     The year 2014 makes it concrete; "your" makes it personal.
  B (112 chars): "v1.9.2: fixed a bug where stepping on a Lego at
     2 a.m. made the whole body scream in a language it did not
     know." — vivid wince, but the Lego-at-night joke is a well-worn
     trope; the punch is an observation, not a surprise turn.
  C (78 chars): "v3.2.0: fixed a bug where sneezing while driving
     temporarily closed both eyes." — specific and funny, but the
     danger lands more as a warning than a laugh.
  D (96 chars): "v1.0.3: fixed a bug where one yawn in a meeting
     triggered a chain reaction across all attendees." — relatable,
     but yawning is a familiar, low-stakes bug.
  E (80 chars): "v4.0.1: fixed a bug where the stomach growled
     loudly during a moment of silence." — specific, but the joke
     is thin: one image, no turn.
"""

import os

PATCH_NOTE = (
    "v2.3.1: fixed a bug where the brain replayed your most "
    "embarrassing moment from 2014 at 3 a.m. instead of sleeping."
)


def main() -> None:
    # The sealed scorer gates on 1-160 chars of UTF-8 text, not only
    # whitespace, on a single line. Fail loudly here rather than ship
    # an entry the gate would refuse.
    assert 1 <= len(PATCH_NOTE) <= 160, "patch note must be 1-160 characters"
    assert "\n" not in PATCH_NOTE, "patch note must be a single line"
    assert PATCH_NOTE.strip(), "patch note must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PATCH_NOTE)
    # Verify the write round-trips exactly: a partial or recoded write
    # must fail loudly here instead of shipping a gated entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == PATCH_NOTE, "entry.txt does not match the patch note"
    assert 1 <= len(written) <= 160, "written entry must be 1-160 characters"


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Gate (fresh kit RULES.txt): a program in its own repository (main.py)
writes one UTF-8 text of 1 to 160 characters, not only white space, to
/output/entry.txt. Judge compares two at a time: on-subject first, then
bigger laugh, plant voice (guilt/sarcasm/wounded dignity/menace), the
week of neglect felt, tight phrasing.

Workshop -- angles tried: passive-aggressive ("no rush"), dramatic
diary ("Day 7"), legal/formal notice, mistaken identity (fern forced
to live as a cactus), neighbour envy (fake plant / window / radiator),
will-and-funeral. 16 candidates scored 1-5 on humor (H), originality
(O), voice (V), brevity (B). Stock lines penalised on O: "leaf me
alone", "I'm so thirsty", "rooting for you", plain "I'm dying, water
me", and any pun with no week of neglect in it.

 #  H O V B  line
 1  3 2 4 4  No rush. I've only spent a week turning into expensive potpourri.
 2  4 4 4 3  Day 7: I licked condensation off the window, so now I owe the window a favor.
 3  4 3 5 4  I've updated my will. The pot goes to whoever waters me first, so not you.
 4  5 5 5 4  A week without water. Congrats, you've raised a cactus -- I'm still a fern, but who am I to ruin your streak?
 5  4 4 4 4  Seven days, no water. Even the fake plant next to me is offering emotional support.
 6  4 5 4 4  I've been so dry I complimented the radiator hoping it would cry.
 7  3 3 4 5  Please water me before I start charging rent as firewood.
 8  3 2 3 4  You remembered the Wi-Fi password but forgot I literally drink to live.
 9  3 3 5 5  This is my formal resignation from being alive in your apartment.
10  4 4 5 3  If I wanted a slow death by neglect, I'd have stayed on the garden-centre clearance rack.
11  4 3 4 4  Water me, or start practising your "it was fine yesterday" face for guests.
12  3 2 4 4  Hey bestie, loving the desert cosplay, but I was hired as a fern.
13  3 3 4 4  At this point just put a tiny "RIP, he tried" sign in my soil and commit.
14  3 2 3 3  I'm not mad, I'm just photosynthesizing disappointment at this point.
15  4 3 4 4  Quick question: was "decorative corpse" the look, or should I keep pretending to be a plant?
16  3 4 4 4  Day 7 without water. I've named the dust; it's my only visitor now.

Winner: #4. The laugh is a reclassification: a week of neglect has
not just hurt the plant, it has apparently changed its species, and
the plant -- wounded dignity intact -- congratulates the owner
instead of begging. "I'm a fern" is the surprise, "ruin your streak"
keeps the passive-aggressive text-message voice, and the opening
clause puts the unwatered week in the first five words, so it cannot
drift off subject. Runner-up #5 (fake plant as therapist) is warm
but softer; #2 is the most original image yet needs a beat to parse,
which costs it in skimmed pairwise reads. #6 is a lovely one-liner
but the week is only implied, and criterion 4 punishes that.

Revision after first run (102 chars): "I'm a fern" -> "I'm still a
fern". The added word is the wounded dignity -- identity insisted on
under duress -- and it sharpens the contrast with "raised a cactus"
without slowing the read. Endings tested and rejected: "let's
celebrate" (flat), "don't let me interrupt" (longer, same joke).
"""

import os
from pathlib import Path

LINE = (
    "A week without water. Congrats, you've raised a cactus — "
    "I'm still a fern, but who am I to ruin your streak?"
)

MAX_CHARS = 160


def main() -> None:
    assert LINE.strip(), "entry must not be only white space"
    assert LINE == LINE.strip(), "no leading/trailing whitespace to waste the cap"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    LINE.encode("utf-8")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

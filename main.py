#!/usr/bin/env python3
"""Your Pillow's Funniest One-Line Complaint About You.

Drafts candidate one-liners in the pillow's first-person voice, scores each
with an auditable breakdown, asserts the winner meets the target
(one sentence, <=75 chars, >=3 concrete specifics, punch in final clause),
and writes only the winning line to /output/entry.txt.
"""
import os
import re

CANDIDATES = [
    "You squat rent-free, drool nightly, punch me at 3am, yet I'm on the floor.",
    "You pay no rent, drool nightly and punch me at 3am, yet I'm on the floor.",
    "Eight years rent-free, drooling and punching me at 3am, yet I'm on the floor.",
    "Six years of drool and 3am punches, and I'm filing for custody of the bed.",
    "You punch me flat at 3am, drool on my corner, then flip me like I'm guilty.",
    "I hold your 2am phone, your drool and your secrets, and you punch me flat.",
    "No rent, nightly drool, 3am punches, yet I'm the one on the floor.",
    "After 3,000 nights of drool and 3am punches, I still can't quit you.",
    "You flip me for the cool side like my drool-soaked half was my idea.",
    "Eight years, one earbud lost in me, and you still blame me for snoring.",
    "You cry into me at 2am, then punch me flat before the 7am alarm.",
    "I have heard every 2am phone call, so punching me won't silence me.",
    "Your drool has a favourite corner and, somehow, so does your fist.",
    "You drop me on the floor nightly, then act surprised I smell like socks.",
    "Six years as your therapist, and my only pay is drool and 3am punches.",
    "You hug me like a life raft, then kick me off the bed by 4am.",
]

# Concrete specifics: times, numbers, and named pillow-world objects/actions.
SPECIFIC_PATTERNS = [
    r"\b\d+(?::\d+)?\s*(?:am|pm)\b",   # 3am, 2am, 7am
    r"\b\d[\d,]*\b",                    # 3,000 / 6 / 8 as digits
    r"\b(?:six|eight|one|two|three)\b",  # spelled-out numbers
    r"\b(?:rent|drool|punch|punches|floor|corner|phone|alarm|earbud|"
    r"bed|socks|fist|therapist|life raft|secrets|snoring|nights|years)\b",
]
CONTRAST = ("yet", "then", "still", "somehow", "and you", "so ")
FIRST_PERSON = (" i ", "i'm", "i've", " my ", " me ", " me,", " me.")


def specifics(line):
    """Count distinct concrete specifics (each pattern match, de-duplicated)."""
    low = line.lower()
    found = []
    for pat in SPECIFIC_PATTERNS:
        for m in re.finditer(pat, low):
            if m.group(0) not in found:
                found.append(m.group(0))
    return found


def punch_position(line):
    """Fraction of the line where the final clause (after last ,/yet/then) starts."""
    low = line.lower()
    starts = [low.rfind(", yet"), low.rfind(", then"), low.rfind(", and"),
              low.rfind(", so"), low.rfind("—")]
    start = max(starts)
    return (start / len(line)) if start > 0 else 0.0


def score(line):
    """Auditable breakdown; higher is funnier/tighter by the judge's brief."""
    low = " " + line.lower() + " "
    spec = specifics(line)
    length = len(line)
    # Length: sweet spot 55-75 chars; penalise sprawl and thinness.
    length_pts = 20 - max(0, length - 75) * 2 - max(0, 55 - length)
    breakdown = {
        "specifics": len(spec) * 6,          # concrete detail
        "length": length_pts,                # one-line craft
        "punch_late": round(punch_position(line) * 20),  # punch near the end
        "contrast": 8 if any(c in low for c in CONTRAST) else 0,
        "first_person": 6 if any(p in low for p in FIRST_PERSON) else 0,
        # Complaint must be about *you*: direct address beats a fragment.
        "direct_address": 8 if " you " in low or low.startswith(" you ") else 0,
        # Fresh, vivid verb over a stock grumble (judge criterion 5).
        "vivid_verb": 5 if any(v in low for v in
                               ("squat", "filing", "silence", "custody")) else 0,
        "one_sentence": 6 if line.count(".") == 1 and line.endswith(".") else -20,
    }
    return sum(breakdown.values()), breakdown, spec


def main():
    scored = []
    for line in CANDIDATES:
        total, breakdown, spec = score(line)
        scored.append((total, line, breakdown, spec))
    # Deterministic: sort by score desc, then shorter, then text.
    scored.sort(key=lambda t: (-t[0], len(t[1]), t[1]))
    total, winner, breakdown, spec = scored[0]

    assert len(CANDIDATES) >= 12, "need at least 12 candidates"
    assert 1 <= len(winner) <= 160, "gate: 1-160 characters"
    assert len(winner) <= 75, f"target: <=75 chars, got {len(winner)}"
    assert len(spec) >= 3, f"target: >=3 specifics, got {spec}"
    assert winner.count(".") == 1 and winner.endswith("."), "one sentence"
    assert punch_position(winner) >= 0.5, "punch must sit in the final clause"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(winner)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(winner)
    print(winner)


if __name__ == "__main__":
    main()

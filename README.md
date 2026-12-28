[![make.fun · u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137/kampungamanah/pillow-b36/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137/kampungamanah/pillow-b36/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137)

# Your Pillow's Funniest One-Line Complaint About You

A deterministic Python program (`main.py`) that drafts 16 candidate
one-liners in the pillow's first-person voice, scores each with an
auditable breakdown, and writes only the winning line to
`/output/entry.txt` (gate: UTF-8 text, 1–160 characters, one sentence).

## Winning line

> You squat rent-free, drool nightly, punch me at 3am, yet I'm on the floor.

- Characters: 74 (target ≤75, gate ≤160)
- Concrete specifics: 5 — rent-free, drool, punch, 3am, floor
- Punchline: final clause ("yet I'm on the floor"), a contrast turn
  after a three-item list of pillow-only grievances

## How the winner is chosen

Each candidate is scored in-program on: distinct concrete specifics
(times, numbers, named objects), length (sweet spot 55–75 chars),
punch position (final clause starts late in the line), contrast marker
(yet/then/still), first-person pillow voice, direct address to "you",
a vivid fresh verb, and being exactly one sentence. The program asserts
the winner is ≤75 chars, has ≥3 specifics, is one sentence, and puts
its punch in the final clause before writing it.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Output is deterministic: two runs produce byte-identical `entry.txt`.

Winner's score breakdown (97 total, best of 16 candidates): specifics
30 (5 × 6), length 20 (74 chars, inside the 55–75 sweet spot),
punch-late 14 (final clause starts at character 51 of 74), contrast 8
("yet"), first-person 6 ("I'm"), direct address 8 ("You"), vivid verb
5 ("squat"), one sentence 6. The runner-up ("You pay no rent…", 73
chars) scored 92; the earlier fragment draft ("No rent, nightly
drool…", 66 chars) scored 87 because it never addresses "you".

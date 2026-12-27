#!/usr/bin/env python3
"""Funniest one-line excuse for falling asleep in a meeting.

Thirteen original candidates, hand-written. Each carries authored
sub-scores (punchline / contrast / first-person voice, 0-10) plus
computed specifics (digit-bearing tokens) and a brevity bonus.
Winner must be <=75 chars (kit cap is 160), have >=3 specifics,
be one line, and win untied.
"""
import os
import re

# (line, punchline, contrast, voice)
CANDIDATES = [
    ("Sorry, slide 47 had 9 bullet points, so my brain took its 15-minute break early.", 7, 6, 8),
    ("I wasn't asleep; at slide 32 I was stress-testing our 4pm contingency nap.", 8, 7, 9),
    ("Forgive me—Q3's 18 KPIs hit minute 40 and my eyelids voted unanimously to adjourn.", 8, 7, 7),
    ("Sorry, 3 budgets in, slide 61: I became our clearest example of downtime.", 9, 8, 8),
    ("My bad: the 2pm sync ran 50 minutes, so my brain clocked out at slide 28.", 7, 6, 9),
    ("I swear slide 54's 12th synergy made my eyes submit their two weeks' notice.", 9, 7, 8),
    ("Sorry—40 min, 6 dashboards, 0 decisions; my brain took the only exit: nap.", 10, 10, 8),
    ("At minute 38, slide 44's font shrank to 8pt and my consciousness followed.", 8, 8, 6),
    ("Forgive me, the 9am standup hit slide 19 and my eyelids went full remote.", 8, 7, 8),
    ("Sorry, after 5 action items and no owner, I volunteered as the office screensaver.", 9, 7, 8),
    ("I nodded at slide 36 because 22 KPIs finally aligned—with my circadian rhythm.", 8, 8, 8),
    ("Sorry, minute 45's 3rd 'quick update' rebooted me like the office Wi-Fi.", 8, 6, 8),
    ("Sorry, slide 58 had 14 charts; my brain hit mute and called it deep work.", 8, 7, 8),
]

CAP = 160
TARGET = 75


def specifics(line):
    return len(re.findall(r"\d+", line))


def score(line, punch, contrast, voice):
    spec = specifics(line)
    brevity = max(0, (90 - len(line)) // 5)
    total = punch * 3 + contrast * 2 + voice + min(spec, 4) * 4 + brevity
    return total, spec, brevity


def main():
    ranked = []
    for line, punch, contrast, voice in CANDIDATES:
        total, spec, brevity = score(line, punch, contrast, voice)
        ranked.append((total, line, punch, contrast, voice, spec, brevity))
    ranked.sort(key=lambda r: -r[0])

    print(f"{'score':>5} {'chars':>5} {'spec':>4} {'punch':>5} {'contr':>5} {'voice':>5} {'brev':>4}  line")
    for total, line, punch, contrast, voice, spec, brevity in ranked:
        print(f"{total:>5} {len(line):>5} {spec:>4} {punch:>5} {contrast:>5} {voice:>5} {brevity:>4}  {line}")

    assert len(CANDIDATES) >= 12
    assert ranked[0][0] > ranked[1][0], "winner must be strictly untied"
    winner = ranked[0][1]
    assert "\n" not in winner and winner.strip() == winner
    assert len(winner) <= TARGET <= CAP, len(winner)
    assert specifics(winner) >= 3, specifics(winner)
    print(f"\nWinner ({len(winner)} chars, {specifics(winner)} specifics): {winner}")

    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(winner + "\n")


if __name__ == "__main__":
    main()

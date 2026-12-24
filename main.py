"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Judge criteria, most important first: on-subject router excuse for
dropping the call, surprise, believable router voice, crisp punchline.
Humor rule from our playbook: one punch, at most 60% of the 160-char
gate, a concrete visual moment, sting in the last clause, and no stock
angles (microwave, blinking lights, cat) that the field will crowd.
"""

import os

TITLE = "Mid-Sneeze Freeze, Router Bails Out"
GATE = 160

CANDIDATES = [
    # Winner: a frozen mid-sneeze face is instantly visible, and the
    # router frames the drop as a rescue in the final clause.
    "Your call froze on your face mid-sneeze; I dropped it before anyone screenshotted.",
    # Runner-up: boss unmuting is relatable, but the exit line is vaguer.
    "I saw your boss unmute, panicked, and chose the one exit nobody could blame me for.",
    # Third: device count is specific, but mother-in-law is a stock angle.
    "I have one job and 47 devices; when your mother-in-law joined, I resigned on the spot.",
]

LINE = CANDIDATES[0]


def check(line):
    stale = ("microwave", "blinking", "cat", "firmware", "buffering")
    assert not any(w in line.lower() for w in stale)
    assert len(set(CANDIDATES)) == 3
    assert all(1 <= len(c) <= GATE for c in CANDIDATES)
    assert "\n" not in line and line.strip() == line
    assert "  " not in line
    assert len(line) <= int(GATE * 0.6), "humor: under 60% of gate"
    assert "mid-sneeze" in line, "specific visual moment"
    assert line.endswith("screenshotted."), "sting in last clause"
    assert 25 <= len(TITLE) <= 45


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{TITLE} | {len(LINE)}/{GATE}: {LINE}")


if __name__ == "__main__":
    main()

"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Pure Python standard library. Writes one line, in the alarm clock's
own voice, to /output/entry.txt. Deterministic: the same line on
every run, no randomness, no network, no input files.

The line (128 characters, gate is 1-200) was picked from the
candidates in DRAFTS.md. Its twist is a small logical trap: the
clock insists it DID ring, and the owner's mid-beep snooze proves
he woke up — just long enough to fire the clock and, absurdly,
rehire it for tomorrow. Concrete alarm detail (7:00, snooze,
mid-beep) keeps it in the clock's voice, and the fire/rehire
ending is quotable on first read.
"""

import os

LINE = (
    "I did ring at 7:00 — you hit snooze mid-beep, so technically "
    "you woke up just long enough to fire me and rehire me for tomorrow."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-200 characters of UTF-8 text, not only whitespace
    — if a future edit breaks the gate, fail loudly instead of
    silently entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 200, "must fit the 1-200 character gate"
    assert line.strip(), "must not be only whitespace"
    assert "  " not in line, "no double spaces"
    assert all(ch.isprintable() for ch in line), "no control characters"
    assert len(line.encode("utf-8")) <= 200, "UTF-8 form fits the gate"
    # The joke's anchors: the concrete alarm detail, the paradox,
    # and the fire/rehire ending. Keep all three if ever edited.
    assert "ring at 7:00" in line, "keep the concrete time"
    assert "snooze mid-beep" in line, "keep the snooze detail"
    assert "woke up just long enough to fire me" in line, "keep the twist"
    assert line.endswith("rehire me for tomorrow."), "keep the ending"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

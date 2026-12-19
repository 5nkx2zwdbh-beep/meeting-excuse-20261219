#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

One English sentence, at most 20 words, something an employee could
actually say to their boss; judged on humor, originality and how
naturally it comes out of a real mouth. Gemini gave a candidate
round on 2026-12-19 (gemini-4-neon); its shower-rehearsal idea was
the keeper because everyone has pre-lived a meeting in the shower.
I rewrote it by hand to fifteen words and swapped the ending for
the filing-cabinet punchline: brain filed it under done. The gate
also caps the text at 150 characters. Hand-written 2026-12-19.
"""
import os
from pathlib import Path

# Fifteen words: rehearsal, shower, and the false "done" stamp.
# Sayable to a boss as-is, no props or calendar excuses needed.
LINE = ("I rehearsed the whole meeting in the shower and my brain "
        "filed it under done.")


def check_line(line):
    # Brief: one sentence, 20 words max. Gate: 150 characters max.
    assert "\n" not in line
    assert len(line.split()) <= 20, len(line.split())
    assert len(line) <= 150, len(line)
    assert line.endswith(".") and line.count(".") == 1
    assert "shower" in line and "filed it under done" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

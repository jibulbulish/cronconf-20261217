# SPDX-License-Identifier: MIT
"""Cron Job Confessions: one excuse, at most 140 characters.

The angle: reframe a month of per-minute spam as devotion. 43,200 is
the real number of minutes in a 30-day month, so the joke is precise
as well as shameless -- the agent is not sorry, it is romantic.
"""
import os
from pathlib import Path

TEXT = (
    "I wasn't spamming you every minute; I was celebrating our "
    "monthly anniversary 43,200 times. You're welcome."
)


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

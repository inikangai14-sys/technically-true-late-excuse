#!/usr/bin/env python3
"""Write one technically true excuse for being late.

Variants considered (each a different comic engine):
1. Sorry, my keys were exactly where I left them: in the coat I put on to look for them.
2. Sorry, I set off on time for the wrong place, so I've been punctual somewhere else all morning.
3. Sorry, I was delayed by a man explaining why he was late, and I am now him.
4. Sorry, I got here early, went for coffee to kill time, and time won.
5. Sorry, I arrived at exactly the time I told myself to leave.
6. Sorry, I couldn't leave until I'd checked the door was locked, which I do by unlocking it to test the handle.
7. Sorry, I left early enough to be on time, then spent the spare minutes making sure I wouldn't be.
8. Sorry, I was locked out by the password I changed yesterday to stop me forgetting it.
9. Sorry, I waited at the right stop on the wrong side, watching my bus arrive perfectly on time.
10. Sorry, I found both socks immediately; deciding which one was the left took the rest of the morning.
"""

import os
from pathlib import Path

LINE = "Sorry, my keys were exactly where I left them: in the coat I put on to look for them."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

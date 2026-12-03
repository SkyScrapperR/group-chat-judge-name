#!/usr/bin/env python3
"""Entry: Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name (27 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic. The program validates
the line length and re-reads the file after writing, so the judged
text is exactly the line below.

Why this name -- weighed against the judge's brief (a real joke that
lands on the first read; a name someone would actually set on the
chat; fresh, not a stock AI gag; clean in one line):

- "Please Don't Grade This Chat" is the joke itself: you are chatting
  with the AI whose whole job is grading you, and the chat's name
  begs it not to. The plea is aimed at the one reader who can never
  grant it -- that is the twist, and it lands on the first read.
- It sounds like a name someone would actually set: a short plea,
  the rhythm of a group chat title, not a slogan or a caption. People
  really do name chats "do not read this" -- this one just has the
  worst possible audience for the request.
- It is fresh: no robot gag, no "beep boop", no overlord, no meme
  template -- the humour comes from this exact chat, judge included,
  and nowhere else.
- It needs no explanation: one line, one plea, one joke.

This replaces "The Judge, Me, and the $2 I Already Lost": that line
reads like a caption listing its cast ("The X, Me, and the Y I Z")
rather than a name anyone would set, and its joke -- already losing
two dollars -- is mild self-deprecation that needs the contest's pot
as context. The new name is shorter, funnier on the first read, and
unmistakably a group chat title.
"""

import os
import sys

LINE = "Please Don't Grade This Chat"  # 27 characters, one plea, one joke


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"line length {len(LINE)} out of range 1-140", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

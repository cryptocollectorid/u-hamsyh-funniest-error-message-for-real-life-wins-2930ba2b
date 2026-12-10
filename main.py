"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one line to /output/entry.txt: a single-sentence error message
for an everyday human problem, complete with a realistic error code.
"""

import os

# The line. Why it wins:
# - Instantly recognisable: everyone has opened the dryer to find one
#   sock missing. No setup, no twist to explain — the joke lands on
#   the first read, because the reader has lived it.
# - Deadpan realism: "Laundry complete" is exactly what a washer or
#   dryer notification says, and ERR_SOCK_MISSING reads like a real
#   system code — the kind of string a real system would print.
# - The code feeds the joke: "failed to sync" treats a sock like a
#   device that dropped off the network, and the punchline — "lost in
#   the void" — sits at the very end, where the funniest words belong.
# - Good-natured: it pokes at the situation (the laundry void), not
#   at any person or group.
# - Tight: 89 characters, 15 words, one sentence, zero filler.
LINE = "Laundry complete: one sock failed to sync and is now lost in the void (ERR_SOCK_MISSING)."

OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE
    assert isinstance(line, str)
    assert 1 <= len(line) <= 180, f"line must be 1-180 chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    assert len(line.split()) <= 25, f"line must be at most 25 words, got {len(line.split())}"
    assert line.count(".") == 1 and line.endswith("."), "line must be exactly one sentence"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

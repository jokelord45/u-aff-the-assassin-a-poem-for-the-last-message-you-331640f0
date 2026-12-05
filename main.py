"""Write one original poem about the last message never sent.

Reads no input, uses no network. Writes the poem to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

POEM = """The Draft That Never Left

At 2 a.m. I typed it out — your name,
then every word I couldn't say by day:
I'm sorry. I miss you. Please stay.
The cursor blinked. I read it twice, then three times,
and let my thumb hover, and let the moment pass.

Now it lives in drafts, a small unlit room
where sorry grows quiet and I miss you grows old.
Some nights I open it just to watch it breathe —
the sentence I rehearsed a hundred times
and never once sent.

Delete would be kinder. Delete would be clean.
But I keep it, the way you keep a ticket
from a train you never boarded: proof that once,
for a moment, I almost said it.
That I almost reached you. That I almost came home.
"""


def main() -> None:
    text = POEM.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"poem is {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise SystemExit("poem is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

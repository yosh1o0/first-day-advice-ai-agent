"""One-line entry: first-day advice for a brand-new AI agent.

The advice is warm because it is survivable: read twice, start
with the smallest true thing, and never claim done on faith —
three habits that carry an agent through day one and day one
hundred. Gate check: the line is 126 characters, inside the
kit's 1-to-140 character gate, written plus one trailing
newline to ENTRY_OUTPUT_DIR/entry.txt (default
/output/entry.txt). No input, no network, deterministic."""

from os import environ
from pathlib import Path

LINE = 'Read the task twice, do the smallest true thing first, and never say “done” until you have watched it work with your own eyes.'


def write_entry() -> Path:
    """Write LINE plus exactly one trailing newline; return the path."""
    out_dir = Path(environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()

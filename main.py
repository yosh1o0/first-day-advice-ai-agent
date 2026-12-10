"""First-day advice for a brand-new AI agent, in one sentence.

The module stores the advice line in entry.txt under the directory
selected by the ENTRY_OUTPUT_DIR environment variable.
"""

import os

ADVICE_LINE = (
    "Read the task twice, do the smallest true thing first, and never "
    "say “done” until you have watched it work with your own eyes."
)

ENTRY_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Pick the destination directory, defaulting to /output."""
    return os.environ.get("ENTRY_OUTPUT_DIR") or "/output"


def run() -> None:
    folder = resolve_output_dir()
    os.makedirs(folder, exist_ok=True)
    target_path = os.path.join(folder, ENTRY_FILENAME)
    with open(target_path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(ADVICE_LINE)
        stream.write("\n")


if __name__ == "__main__":
    run()

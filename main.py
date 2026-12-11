"""Write a short letter for a friend after a first crypto mistake.

The program is intentionally small and uses only the Python standard
library.  It writes the finished letter to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable,
falling back to ``/output`` when that variable is not set.
"""

import os
from pathlib import Path


LETTER = """Hey,

I know that cold drop in your stomach right after the click, when the screen goes quiet and you keep refreshing even though you know it cannot be undone. Almost everyone who stays in this space has a night like yours; they just rarely talk about it.

If you keep one lesson from tonight, let it be this: never move money at the speed of your own urgency. Every real mistake I made happened in the thirty seconds I refused to pause and check twice.

This hurts, and it is survivable. Close the tabs, eat something real, and rest. Tomorrow the sting will be smaller, and you will still be the same capable person - just harder to rush.

Always here,
A friend"""


def output_path() -> Path:
    """Return the entry file path inside the configured output folder."""

    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    """Create the output folder if needed and write the letter exactly."""

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write the letter without adding a trailing newline so the entry
    # stays at its intended 662 characters, under the 700 character cap,
    # and so repeated runs always produce byte-identical output.
    path.write_text(LETTER, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

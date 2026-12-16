"""3 A.M. Outage Status entry: one calm line.

Writes the entry to entry.txt inside $MAKEFUN_OUTPUT_DIR when set,
otherwise /output/entry.txt, falling back to ./entry.txt.
Stdlib only, deterministic.
"""

import os
from pathlib import Path

# Honest about the unknown cause, a timed next update, and coffee
# deployed as the one piece of good news. Calm beats confident.
ENTRY_LINE = (
    "3 a.m. status: production is down, we're on it so you can "
    "sleep -- cause not yet found, next update in 20 min, "
    "coffee: deployed."
)


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    payload = ENTRY_LINE + "\n"
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()

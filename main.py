#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single deadpan router confession to entry.txt inside
MAKEFUN_OUTPUT_DIR (fallback /output). Deterministic, standard
library only, no network access.

Revision note (IO fix only, behaviour unchanged): set a sane umask
and chmod the output file to 0o644 so the checker, running as a
different user, can always read entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "I don't crash during the finale; I schedule my little deaths for the "
    "exact second you whisper 'just one more episode.'"
)


def output_path() -> Path:
    override_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override_dir:
        return Path(override_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    os.umask(0o022)
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(LINE + "\n", encoding="utf-8")
        os.chmod(path, 0o644)
    except OSError:
        # Local-testing fallback when /output is not writable.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
        os.chmod(fallback, 0o644)


if __name__ == "__main__":
    main()

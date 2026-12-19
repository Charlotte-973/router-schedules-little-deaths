#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single deadpan router confession to entry.txt inside
MAKEFUN_OUTPUT_DIR (fallback /output). Deterministic, standard
library only, no network access.

Revision note (IO fix only, behaviour unchanged): set a sane umask
and chmod the output file to 0o644 so the checker, running as a
different user, can always read entry.txt. The write itself lives
in write_entry() below so the primary path and the local fallback
share exactly one implementation and cannot drift apart.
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


def write_entry(path: Path) -> None:
    """Create the parent directory and write the confession line.

    The file is written in one go with a trailing newline, then its
    permissions are pinned to 0o644 regardless of the caller's umask
    history, so any later reader can open it.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = LINE + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)


def main() -> None:
    os.umask(0o022)
    path = output_path()
    try:
        write_entry(path)
    except OSError:
        # Local-testing fallback when /output is not writable.
        write_entry(Path("output/entry.txt"))


if __name__ == "__main__":
    main()

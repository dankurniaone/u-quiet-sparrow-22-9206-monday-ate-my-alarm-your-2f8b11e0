"""Monday Ate My Alarm: one-line excuse entry."""

import os
from pathlib import Path

LINE = (
    "Sorry, boss. My alarm woke Mrs Hart, who banged on the wall "
    "till I killed it. She knows where I sleep; you only know I'm late."
)


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path("output"))
    return dirs


def main():
    if not 0 < len(LINE) <= 160:
        raise ValueError("entry must be 1-160 characters")
    seen = set()
    for directory in output_dirs():
        key = str(directory)
        if key in seen:
            continue
        seen.add(key)
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()

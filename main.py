import os
from pathlib import Path

LINE = (
    "Dear team, I'm so sorry: I just deleted prod \u2014 11 years, 8.4M customers, "
    "entirely my fault. Backup's restoring; I'll stay all night rebuilding "
    "every gap. Please accept one washed grape on a napkin."
)


def main() -> None:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

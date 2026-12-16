# Entry line: 117 characters, within the 120-character limit.
import os
from pathlib import Path

LINE = (
    "3:07 a.m.: I've guarded the empty bowl for 41 minutes, "
    "Gerald the houseplant saw it all, and dinner is now breakfast."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

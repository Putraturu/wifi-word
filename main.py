import os
from pathlib import Path


WORD = "Scapegoat"


def main():
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(WORD.strip(), encoding="utf-8")
    return entry


if __name__ == "__main__":
    main()

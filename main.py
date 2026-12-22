import os
from pathlib import Path

# Revised from the flatter 128-character draft: a specific 3:02 timestamp,
# the third lift, and the mug offering to pretend the glare never happened
# give the text a sharper voice and a twist in the final words.
ENTRY = (
    "3:02 PM. Your mug. That's the third time you've lifted me, sipped air, "
    "and glared like I did it. Refill me and I'll pretend it never happened."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one non-blank line of 1-160 characters")
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

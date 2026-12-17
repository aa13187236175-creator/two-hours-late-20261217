"""Two hours late: one believable-but-ridiculous text to the boss."""
import os
from pathlib import Path

# Under 25 words: an apology, a personified alarm, a consequence, and a
# departure already in motion — believable enough, absurd enough.
LINE = (
    "Sorry — my alarm ghosted me at 6 and I woke up two hours into "
    "the consequences. Leaving now, coffee-less and appropriately ashamed."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert len(LINE.split()) <= 25 and len(LINE) <= 180, LINE
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

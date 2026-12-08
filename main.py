"""One Star, Crispy Leaves.

Craft: a star rating opens in review voice, then three escalating
caretaking crimes -- sunless corner, six weeks of ignored crispy
leaves, a panic drowning in leftover iced coffee -- build comic timing
before the plant's deadpan verdict on photosynthesizing here again.
Specific, visual, and unmistakably in the plant's own voice.
"""

import os
from pathlib import Path

ENTRY = (
    "1/5 stars: Shoved me in a sunless corner, ignored my crispy leaves "
    "for six weeks, then panicked and drowned me in leftover iced coffee. "
    "Would not photosynthesize here again."
)
MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()

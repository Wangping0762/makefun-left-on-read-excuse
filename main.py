"""An excuse for the reply that only ever existed in someone's head."""

from pathlib import Path
import os

EXCUSE = (
    "Sorry, I read it in the shower, composed a brilliant reply "
    "in my head, and my brain proudly marked it as sent."
)
LIMIT = 240


def checked_excuse():
    cleaned = " ".join(EXCUSE.split())
    assert cleaned and len(cleaned) <= LIMIT
    return cleaned


def save_entry():
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(checked_excuse() + "\n", encoding="utf-8")


save_entry()

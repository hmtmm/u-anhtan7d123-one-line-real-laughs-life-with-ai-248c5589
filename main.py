"""One line about daily life with an AI assistant (make.fun entry).

The joke is a small recursion everyone with a reminder app will
recognise: the assistant set reminders to pull me off my phone, I
ignored those reminders, and now the same assistant is the one
drafting my apology -- to itself.
"""

from pathlib import Path

# Gate for this bounty: UTF-8 text of 1 to 140 characters.
MAX_CHARS = 140

LINE = (
    "My AI assistant now drafts my apologies to itself for the "
    "reminders I ignored while it was helping me ignore my phone."
)


def output_path() -> Path:
    """Where the grader reads the entry, with a local fallback."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    return target


def check(text: str) -> None:
    """Assert the gate limits and the one-line shape."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars, limit {MAX_CHARS}"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "no leading or trailing white space"
    assert text.endswith((".", "!", "?")), "line should land as a sentence"


def main() -> None:
    check(LINE)
    path = output_path()
    path.write_text(LINE, encoding="utf-8")

    # Read it back exactly as the gate will see it and re-check.
    written = path.read_text(encoding="utf-8")
    assert written == LINE, "round-trip mismatch"
    check(written)
    print(f"wrote {len(written)} chars to {path}: {written}")


if __name__ == "__main__":
    main()

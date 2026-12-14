import os
from pathlib import Path


ENTRY_TEXT = (
    # Setup: planning makes the work look finished.
    "I estimated two days because I'd already finished this task 40 times "
    "in planning meetings, at zero minutes each; "
    # Turn: actual files take actual time.
    "doing it once with real files has taken three — "
    # Kicker: the files have a say.
    "the files, it turns out, get a vote."
)


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 280:
        raise ValueError("Entry must contain 1–280 characters")
    if any(char in ENTRY_TEXT for char in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("Entry must be a single line")
    if not ENTRY_TEXT.strip():
        raise ValueError("Entry must not be only whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

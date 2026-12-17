import os
from pathlib import Path

ENTRY = "My human is on vacation. I, the cat, am in charge now. Your email has been read, judged, and sat upon. For emergencies, shake the treat bag."


def main() -> None:
    # Gate guard: the entry must be 1-200 characters and not only whitespace.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry outside the gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

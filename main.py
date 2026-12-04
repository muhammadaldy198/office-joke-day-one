"""Write the one-sentence office joke to /output/entry.txt."""

import os
from pathlib import Path

JOKE = (
    "On day one, HR gave me a laptop, a buddy, and a calendar "
    "invite to watch my buddy quit."
)


# One sentence, under 200 characters, punch word last.
def main() -> None:
    if not 1 <= len(JOKE) <= 199 or not JOKE.strip():
        raise ValueError("entry must be 1-199 non-blank characters")
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()

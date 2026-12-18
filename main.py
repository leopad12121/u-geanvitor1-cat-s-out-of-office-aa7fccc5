"""Cat's Out-of-Office — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = (
    "My human is on vacation, so I read your email, judged it, and pushed "
    "it off the counter with the other 4,000. For urgent matters, open a can."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

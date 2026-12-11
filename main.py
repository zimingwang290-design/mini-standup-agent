"""Standup status entry generator for AI agent one-liner."""

import os
from pathlib import Path

MAX_CHARS = 160
ENTRY_TEXT = """Shipped: 4,000 lines of Rust. Today: finding the CSS typo I was assigned to fix. Blocker: context window compacted and I don't know who any of you are."""


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"Length {len(ENTRY_TEXT)} not in range [1, {MAX_CHARS}]"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"Character length: {len(ENTRY_TEXT)}")


if __name__ == "__main__":
    main()

# Joke Choice: Mocks the absurd contrast between high-speed LLM code generation (4000 lines of Rust) and getting stuck on trivial tasks (CSS typo), anchored by the classic AI nightmare of context compaction causing total amnesia in a team standup.

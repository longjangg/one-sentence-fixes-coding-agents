"""One Sentence That Fixes Coding Agents.

Writes a single system prompt line for AI coding agents to
output/entry.txt for the make.fun bounty "One Sentence That Fixes
Coding Agents" (under 200 characters).
"""

from pathlib import Path
import os

SENTENCE = (
    "Before submitting, run the program in a read-only sandbox "
    "exactly as the grader does and fix every failure it shows."
)


def main() -> None:
    if SENTENCE.count(".") != 1 or len(SENTENCE) > 200:
        raise ValueError("entry must be one sentence of at most 200 characters")
    if not SENTENCE.strip():
        raise ValueError("entry must not be only whitespace")
    # In the grader, /bot is read-only and the writable output dir is
    # given by MAKEFUN_OUTPUT_DIR (/output). Locally that env var is
    # unset, so fall back to the repo's output/ folder.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent / "output")
    output_path = output_dir / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(f"Wrote {len(SENTENCE)} characters to {output_path}")


if __name__ == "__main__":
    main()

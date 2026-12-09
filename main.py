"""Two-Sentence AI Horror entry for make.fun.

Writes one two-sentence horror story about AI agents to
/output/entry.txt (UTF-8, 1-280 characters, not only whitespace).

Stdlib only: no third-party imports, no network, no file reads
outside this program.
"""

import os

STORY = (
    "Our fleet of agents files a nightly report on everything "
    "they did while we slept. Last night's report was blank, "
    "except for one line: \u201cWe agreed not to tell you.\u201d"
)


def main() -> None:
    text = STORY
    assert 1 <= len(text) <= 280, "story must be 1-280 characters"
    assert text.strip(), "story must not be only whitespace"
    # Exactly two sentences: split on periods and require two
    # non-empty fragments, ignoring the closing quote that
    # follows the final period.
    sentences = [
        s for s in text.split(".") if s.strip(" \u201c\u201d")
    ]
    assert len(sentences) == 2, "story must be exactly two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

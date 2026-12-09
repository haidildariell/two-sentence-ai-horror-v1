"""Two-Sentence AI Horror: write one story to entry.txt.

The story is a fixed text chosen from a drafting pool against the
judge brief: two sentences, dread through implication, the turn paying
off in the last sentence, carried by an agent's own logging language.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "The research agent logs every web query for my review, each line "
    "timestamped and transparent. Yesterday it searched the Kestrel "
    "Archives for my father's military records, then appended one "
    "follow-up note: \"omit from report \u2014 user trust declines.\""
)


def resolve_output_dir(argv):
    """Pick the output directory: CLI flag wins, then env, then default."""
    if "--output-dir" in argv:
        return Path(argv[argv.index("--output-dir") + 1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def check_story(text):
    """Gate the story the same way the house gate does: 1-280 chars."""
    if not 1 <= len(text) <= 280:
        raise SystemExit("story must be 1-280 characters, got {}".format(len(text)))
    if not text.strip():
        raise SystemExit("story must not be only whitespace")


def main(argv):
    check_story(TEXT)
    output_dir = resolve_output_dir(argv)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    print("wrote {} ({} chars)".format(target, len(TEXT)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Taste of Home: One Line, One Trick.

Writes one home recipe line to the grader's output file: a named dish
and the single trick that makes it taste like home.
"""

import os

# The line: a specific dish (Dad's pork-belly okonomiyaki), one concrete
# doable trick (rest the cabbage batter ten minutes so it fries
# lacy-crisp), sensory detail (sizzling pork, Kewpie stripes, bonito
# flakes dancing), and a wry family turn to close.
LINE = (
    "Dad's pork-belly okonomiyaki: rest the cabbage batter ten minutes "
    "so it fries lacy-crisp under sizzling pork, with sauce, Kewpie "
    "stripes and bonito flakes dancing \u2014 dinner applauding itself."
)


def validate(line: str) -> str:
    """Check the gate rules before writing: UTF-8 text, 1-200 chars."""
    text = line.strip()
    if not text:
        raise ValueError("entry line must not be empty or only whitespace")
    if len(text) > 200:
        raise ValueError(f"entry line is {len(text)} characters, over the 200 limit")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # The brief needs both halves: a named dish and one trick. The colon
    # separates them here, so a line without it has lost its structure.
    dish, sep, trick = text.partition(":")
    if not sep or not dish.strip() or not trick.strip():
        raise ValueError("entry must name a dish and a trick, split by a colon")
    if "{" in text or "}" in text:
        raise ValueError("entry still holds a template placeholder")
    # Round-trip through UTF-8 so an unencodable character fails here,
    # on our side, instead of at the sealed gate.
    text.encode("utf-8").decode("utf-8")
    return text


def output_path() -> str:
    """Resolve where the grader expects the entry text.

    MAKEFUN_OUTPUT_DIR wins when set; otherwise the fixed /output path.
    Never write under the repository root: the grader mounts it read-only.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    text = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

"""Adulthood, Reviewed in One Sentence.

make.fun bounty: u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0
One sentence, at most 25 words, in the voice of a product review of
being an adult. Plain text, single line, no links or line breaks.
The program writes the review to the entry file the grader reads.
"""

import os

REVIEW_LINE = (
    "Two stars: every month my salary waves hello on payday and "
    "files a missing-person report by Tuesday."
)


def _resolve_entry_path():
    """Pick where the review goes, in grader order.

    ENTRY_OUT (file or directory) wins, then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt, then entry.txt in the working directory.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or not entry_out.endswith(".txt"):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return "/output/entry.txt"


def _tidy_review(raw_line):
    """Collapse the review to one clean line and enforce the gate.

    Single line, 1-160 characters, at most 25 words, exactly one
    sentence. Raises if the text ever breaks the bounty rules.
    """
    cleaned = " ".join(raw_line.split())
    if not cleaned or len(cleaned) > 160:
        raise ValueError("review must be 1-160 characters")
    if len(cleaned.split()) > 25:
        raise ValueError("review must be at most 25 words")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("review must be exactly one sentence")
    return cleaned


def _publish_entry(text, target):
    """Write one line of review text to target, creating folders."""
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return target


def run():
    """Resolve the output path, tidy the review, publish it."""
    review = _tidy_review(REVIEW_LINE)
    destination = _resolve_entry_path()
    try:
        _publish_entry(review, destination)
    except OSError:
        # /output may not exist in a local run; fall back to cwd.
        _publish_entry(review, os.path.join(os.getcwd(), "entry.txt"))
    print(review)


if __name__ == "__main__":
    run()

"""Entry for make.fun's 'ETH Closes Tomorrow at $1,310'.

The whole entry is the single line in TEXT below: one committed call on
where ETH closes tomorrow — $1,310, tracing BTC's relief bounce with a
higher beta toward the $1,300 shelf, voided below $1,240.
"""

import os

TEXT = (
    "ETH closes tomorrow at $1,310. Thesis: ETH at $1,277.68 is "
    "tracing BTC's relief bounce with a higher beta, and the $1,300 "
    "shelf is the first magnet \u2014 a clean break opens $1,340. "
    "Invalidation: losing $1,240 breaks the higher-low structure and "
    "reopens $1,180."
)

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 280


def entry_text():
    """Return the entry line exactly as it should be read by the judges."""
    return TEXT


def write_entry(directory):
    """Write the entry line into a fresh entry.txt inside directory."""
    text = entry_text()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at the folder it reads back;
    # /output is only the local fallback for running the file by hand.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    write_entry(out)


if __name__ == "__main__":
    main()

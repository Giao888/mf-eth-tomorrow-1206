"""ETH Tomorrow — the sharpest price call. Entry for make.fun.

The call: ETH closes tomorrow at $1,310, riding Bitcoin's relief
bounce with a higher beta toward the $1,300 shelf — with the level
that breaks the thesis stated in the same breath. One line,
delivered to entry.txt in the harness output folder.
"""

import os

CALL = (
    "ETH closes tomorrow at $1,310. Thesis: ETH at $1,277.68 "
    "is tracing BTC's relief bounce with a higher beta, and "
    "the $1,300 shelf is the first magnet \u2014 a clean break "
    "opens $1,340. Invalidation: losing $1,240 breaks the "
    "higher-low structure and reopens $1,180."
)

ROOM = 600
OUT_FILE = "entry.txt"


def eth_call():
    """Return the ETH call, checked against the 600-char gate.

    A call without its invalidation is just a wish; this one
    names the magnet above and the level that breaks it.
    """
    if not 1 <= len(CALL) <= ROOM:
        raise ValueError("call must fit the 600-character gate")
    return CALL


def file_call(folder):
    """Write the call into folder as entry.txt, exact bytes only."""
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, OUT_FILE), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(eth_call())


def main():
    # MAKEFUN_OUTPUT_DIR comes from the harness; /output is the
    # by-hand fallback.
    file_call(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()

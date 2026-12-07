#!/usr/bin/env python3
"""GPS: confidently lost.

A tiny navigator that counts its own source code, then announces
arrival somewhere it definitely is not. Deterministic: the same
file always prints the same line, and the GPS is wrong every time.
"""

import pathlib


def count_source(path):
    """Count the lines of this very file, by kind."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    code = [ln for ln in lines if ln.strip() and not ln.strip().startswith("#")]
    comments = [ln for ln in lines if ln.strip().startswith("#")]
    # Only comment lines can hold a TODO: the counting code itself
    # mentions the word, and the GPS should not count its own mouth.
    todos = sum(ln.upper().count("TODO") for ln in comments)
    return {
        "lines": len(lines),
        "code": len(code),
        "comments": len(comments),
        "todos": todos,
    }


def navigate(stats):
    """Turn the file's own numbers into an arrival announcement.

    The GPS trusts its arithmetic completely. It should not.
    """
    satellites = max(1, stats["lines"] // 9)
    cornfields = stats["todos"] + 1
    cows = 1
    roads = 0
    return (
        "You have arrived at your destination: "
        f"{cornfields} cornfields, {roads} roads, {cows} cow, "
        f"and {satellites} satellites all insisting this is correct."
    )


def main():
    stats = count_source(pathlib.Path(__file__))
    print(navigate(stats))


if __name__ == "__main__":
    main()

# TODO: ask the cow for directions.

#!/usr/bin/env python3
"""GPS one-liner: the navigator that has no idea where you are.

The GPS speaks with total confidence about a place that is not on any
map. Every number in the printed line is counted from this very file,
so the program counts its own confusion as it prints it.
"""

from pathlib import Path


def count_source():
    """Count this file's own lines, TODOs and comment lines."""
    text = Path(__file__).read_text(encoding="utf-8")
    lines = text.splitlines()
    total = len(lines)
    todos = sum(1 for line in lines if "TODO" in line)
    comments = sum(1 for line in lines if line.strip().startswith("#"))
    return total, todos, comments


def build_line():
    """Build the one line from the file's own numbers.

    TODO: the satellite count is lines // 9, so adding lines to this
    file buys the GPS more satellites and even more misplaced confidence.
    TODO: the recalculation count grows with every line, exactly like
    a real GPS that recalculates instead of admitting it is lost.
    """
    total, todos, comments = count_source()
    satellites = total // 9
    recalculations = total + todos
    return (
        f"You are not lost -- after {recalculations} recalculations, "
        f"{satellites} satellites agree: this cornfield was always "
        f"your destination, and the map is wrong."
    )


def main():
    """Print exactly one line: the GPS, confidently wrong."""
    print(build_line())


if __name__ == "__main__":
    main()

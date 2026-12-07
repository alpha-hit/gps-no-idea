#!/usr/bin/env python3
"""A GPS unit that has completely lost itself.

It surveys its own repository -- every Python file, every line, every
comment, every TODO, every test -- and uses those honest counts to work
out exactly how lost it is. Then it prints exactly one line: the verdict.
"""

import os


def repo_root():
    """The directory this file lives in."""
    return os.path.dirname(os.path.abspath(__file__))


def measure(root):
    """Count the repository's Python files, lines, comments, TODOs, tests."""
    py_files = 0
    total_lines = 0
    comment_lines = 0
    todo_lines = 0
    test_files = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
        for name in sorted(filenames):
            if not name.endswith(".py"):
                continue
            py_files += 1
            if name.startswith("test_") or name.endswith("_test.py"):
                test_files += 1
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8", errors="ignore") as handle:
                for line in handle:
                    total_lines += 1
                    stripped = line.strip()
                    if stripped.startswith("#"):
                        comment_lines += 1
                    if "TODO" in line:
                        todo_lines += 1
    return {
        "files": py_files,
        "lines": total_lines,
        "comments": comment_lines,
        "todos": todo_lines,
        "tests": test_files,
    }


def lostness(stats):
    """Turn the repo counts into a lostness score from 0 to 100."""
    score = stats["lines"] + 7 * stats["files"] + 3 * stats["todos"]
    score -= 2 * stats["comments"]
    if score < 0:
        score = 0
    if score > 100:
        score = 100
    return score


def plural(count, singular, plural_form=None):
    """Return '1 file' or '3 files' style text for a count."""
    if count == 1:
        return "1 " + singular
    return str(count) + " " + (plural_form or singular + "s")


def one_liner(stats):
    """Build the single verdict line from the measured numbers."""
    score = lostness(stats)
    return (
        "GPS: after {files}, {lines} lines, {todos} "
        "and {tests}, I have zero satellites, {comments} "
        "I cannot read, and a lostness score of {score}/100 -- "
        "you are lost, and frankly, so am I.".format(
            files=plural(stats["files"], "Python file"),
            lines=stats["lines"],
            todos=plural(stats["todos"], "TODO"),
            tests=plural(stats["tests"], "test"),
            comments=plural(stats["comments"], "signpost"),
            score=score,
        )
    )


def main():
    line = one_liner(measure(repo_root()))
    print(line)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()

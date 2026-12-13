#!/usr/bin/env python3
"""Write one deadpan excuse for being late to the entry output file."""

import os

LINE = "My GPS rerouted me through my ex's wedding. I stayed for cake."


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(name)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(expected)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == expected, "written output must round-trip byte-identically"


if __name__ == "__main__":
    main()

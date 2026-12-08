"""data2-oneliner-v2: one-line explanation for renaming every variable to data2.

Writes the final one-liner to MAKEFUN_OUTPUT_DIR/entry.txt when set,
otherwise to /output/entry.txt. Deterministic, stdlib only.
"""

import os

LINE = (
    'The compiler stopped complaining at 9:41 AM and now prints one error, '
    '"expected data2, found data2," while the CI server fan settles into '
    "a steady hum."
)


def build_line():
    """Return the entry line exactly as specified."""
    return LINE


def output_path():
    """Resolve the entry output path from the environment."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def write_entry(path, text):
    """Write the entry text to path with a trailing newline, mode 0644."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


def main():
    write_entry(output_path(), build_line())


if __name__ == "__main__":
    main()

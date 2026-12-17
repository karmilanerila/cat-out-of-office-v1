"""Cat's Out-of-Office: write the cat's auto-reply line to entry.txt."""

import os

LINE = (
    "Owner on vacation until Friday, so I check email at 3 a.m. by "
    "sprinting over his keyboard. Whatever I type is final — Mara the "
    "sitter has already seen 'asdfghjkl' and nodded."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def check_line(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    return line


def main():
    check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

"""Write a one-sentence dev horror story to an output file.

Resolves the output path from MAKEFUN_OUTPUT_DIR, OUTPUT_PATH, a
command-line argument, or the default /output/entry.txt, creates any
missing parent directories, and writes the sentence as UTF-8 text with
no trailing newline and no extra output.
"""

import os
import sys

SENTENCE = "I ran rm -rf on the wrong folder, and the terminal's only consolation was that the backup drive was mounted inside it."


def resolve_output_path():
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return output_path

    script_path = os.path.realpath(__file__)
    args = [a for a in (sys.argv[2], sys.argv[1]) if a] if len(sys.argv) > 2 \
        else [a for a in sys.argv[1:] if a]
    for arg in args:
        if not arg:
            continue
        if os.path.realpath(arg) == script_path:
            continue
        if os.path.isdir(arg):
            return os.path.join(arg, "entry.txt")
        return arg

    return "/output/entry.txt"


def main():
    if not 1 <= len(SENTENCE) <= 200:
        print("error: sentence must be between 1 and 200 characters",
              file=sys.stderr)
        return 1
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Write one funny line: the excuse a cat gave for knocking it over."""

import os
import sys

# Final line, chosen over gravity-audit / ceramic-dare / eye-contact drafts:
# an unrepentant admission, owner negligence as the excuse, and a concrete
# twist — the one safe place in the house is beside the scratching post the
# cat refuses to touch on principle.
LINE = (
    "Of course I knocked it over. If you wanted it safe, you'd have put it "
    "beside my $60 scratching post — still in its plastic after two years, "
    "untouched on principle."
)


def main(argv):
    if not LINE.strip() or "\n" in LINE or len(LINE) > 280:
        raise ValueError("entry must be one non-empty line of at most 280 characters")
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

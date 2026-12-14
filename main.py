# Ember Taste Of Home — one home recipe line for the make.fun
# bounty "Taste of Home: One Line, One Trick": a named dish and
# the single trick that makes it taste like home.
#
# The trick is concrete and doable: a spoon of sizzling
# fried-shallot oil over each bowl at serving time. The text is
# a fixed string in this file, so both grading runs write the
# same bytes. Python 3 standard library only, no network.
#
# The program creates /output if missing and writes only
# entry.txt inside it. It never removes or recreates the
# /output directory itself, since the grader's /output is a
# mount point.

import os

TEXT = (
    "Mum's chicken soup: spoon sizzling fried-shallot oil "
    "over each steaming bowl so gold beads bloom and sweet "
    "onion fills the room — Dad, 'just passing,' appears "
    "holding an empty bowl."
)

# Sealed gate: UTF-8 text, 1-200 characters, not only whitespace.
# The task also asks for one line, so forbid newlines.
assert 1 <= len(TEXT) <= 200, len(TEXT)
assert TEXT.strip() == TEXT
assert "\n" not in TEXT


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8"
    ) as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

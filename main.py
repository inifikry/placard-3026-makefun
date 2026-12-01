"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card (a single sentence, 199 characters)
to /output/entry.txt, explaining the 2026 microwave oven to archaeologists
of the year 3026. The text names concrete particulars of the real object
and its owners' habits, and holds the flat, official voice of a real
curatorial label throughout.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, not
only white space. This text is 199 characters, one sentence, plain ASCII.
"""

import os

TEXT = (
    "Microwave oven, 2026: a steel box that heated food with invisible "
    "waves, its timer routinely set for three minutes, its door routinely "
    "opened after forty-five seconds, and its beep routinely ignored."
)


def main() -> None:
    # Self-check against the published gate before writing anything:
    # 1-280 UTF-8 characters, not only white space, exactly one sentence.
    assert 1 <= len(TEXT) <= 280, "text outside the 1-280 character gate"
    assert TEXT.strip(), "text must not be only white space"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

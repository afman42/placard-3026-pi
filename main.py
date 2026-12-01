"""make.fun entry: Placard from 3026.

Writes one museum wall card (one sentence, UTF-8, 1-280 characters) to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output). Deterministic.
"""

import os

# Refinement pass: "running on" -> "on", and "usually at night" ->
# "always at night", which is sharper and collides with the 03:00 detail.
TEXT = (
    "Domestic smoke alarm, c. 2026, sealed to the ceiling and on a ten-year "
    "battery, chirped once every forty seconds when that battery failed, "
    "always at night, until a householder stood on a chair at 03:00 and "
    "pressed a button that silenced it for nine hours."
)

MAX_CHARS = 280


def fit(text):
    """Shorten by dropping trailing clauses until the hard gate passes."""
    text = " ".join(text.split())
    while len(text) > MAX_CHARS:
        cut = text.rstrip(".")
        for sep in (", ", "; ", " "):
            idx = cut.rfind(sep)
            if idx > 60:
                text = cut[:idx].rstrip(" ,;") + "."
                break
        else:
            text = cut[: MAX_CHARS - 1] + "."
    return text


def main():
    text = fit(TEXT)
    assert 1 <= len(text) <= MAX_CHARS, "length gate failed"
    # One final period, plus the single abbreviation period in "c. 2026".
    assert text.endswith("."), "must end with a period"
    assert text.count(".") == 2, "must be exactly one sentence"
    assert "\n" not in text, "must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)

    print(len(text))
    print(text)


if __name__ == "__main__":
    main()

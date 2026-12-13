"""Review of being human entry.

Writes one single-line review to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Final version (v7): a product
review frame (broken sleep mode) mapped onto a specific body failure
(one leg falling asleep while the rest of the body refuses sleep),
with minute and time anchors and a star rating as the format piece.
"""

import os

ENTRY = "Sleep mode is broken: one leg falls asleep in 4 minutes, the rest of me refuses until 2 a.m. ★★★☆☆"


def validate(entry):
    """Check the entry stays a single short line within the word cap.

    Also require the star-rating format piece at the end and reject
    leading or trailing whitespace so the written file is exactly the
    review line and nothing else.
    """
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert len(entry.split()) <= 25, len(entry.split())
    assert 100 <= len(entry.encode("utf-8")) <= 150, len(entry.encode("utf-8"))
    assert entry.endswith("☆"), "entry must end with the star rating"
    return entry


validate(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

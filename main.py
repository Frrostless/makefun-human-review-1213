"""Review of being human entry.

Writes one single-line review to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Final version (v6): a product
review frame (expired warranty) mapped onto a specific body failure
(a sneeze injuring the back), with age and time anchors and a star
rating as the format piece.
"""

import os

ENTRY = "Warranty expired at 37: one sneeze at 9 a.m. and my back files for workers' compensation. ★★★☆☆"


def validate(entry):
    """Check the entry stays a single short line within the word cap."""
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry.split()) <= 25, len(entry.split())
    assert 100 <= len(entry.encode("utf-8")) <= 150, len(entry.encode("utf-8"))
    return entry


validate(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

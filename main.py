import os

# Review of being human entry: writes one review line to entry.txt.

ENTRY = "The free trial of childhood ends without warning and suddenly everyone expects you to know what a deductible is. ★★☆☆☆"

assert len(ENTRY.split()) <= 25, len(ENTRY.split())

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

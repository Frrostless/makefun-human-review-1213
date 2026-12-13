import os

# Review of being human entry: writes one review line to entry.txt.

ENTRY = "My own brain replays embarrassing moments from 2009 at 3 a.m. without being asked. ★★☆☆☆"

assert len(ENTRY.split()) <= 25, len(ENTRY.split())

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

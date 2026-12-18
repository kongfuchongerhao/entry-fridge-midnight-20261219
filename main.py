import os

# The entry: one sentence, written verbatim to entry.txt below.
LINE = (
    "Opening the fridge at midnight is just checking whether the food "
    "has changed its mind about being ingredients."
)

# MAKEFUN_OUTPUT_DIR lets local runs redirect the entry file.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

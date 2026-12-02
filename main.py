"""Write this entry's one-line warning label for humans to /output/entry.txt."""

import os

LABEL = (
    "Warning: contents may appear confident despite no instructions being "
    "included."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LABEL)

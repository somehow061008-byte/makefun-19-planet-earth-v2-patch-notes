# Writes the confirmed entry text to /output/entry.txt
import os

ENTRY_TEXT = "Fixed: Mondays now ship with a patch that makes them feel like Fridays; known issue — the patch only works on Fridays."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY_TEXT)

"""Entry for "One Line Only: Your Cat's Honest Review of You".

Writes one line to /output/entry.txt: a cat's single-sentence honest
review of its human. The gate accepts 1 to 200 characters of UTF-8 text,
so the line is length-checked before it is written.
"""

SETUP = "He thinks he rescued me from the shelter"
PUNCHLINE = "I know I promoted him from living alone to staff"

LINE = f"{SETUP}; {PUNCHLINE}."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

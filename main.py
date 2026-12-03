"""Entry for "One Line Only: Your Cat's Honest Review of You".

Writes one line to /output/entry.txt: a cat's single-sentence honest
review of its human. The gate accepts 1 to 200 characters of UTF-8 text,
so the line is length-checked before it is written.

The review is assembled from the human's belief and the cat's correction,
so the contrast — the whole joke — stays explicit in the source.
"""

HIS_BELIEF = "He thinks he rescued me from the shelter"
HER_CORRECTION = "I know I promoted him from living alone to staff"

LINE = f"{HIS_BELIEF}; {HER_CORRECTION}."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

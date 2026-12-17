"""Grandma's funniest one-line text (<=120 chars).

Screened from ~28 variants in VARIANTS.md; winner pairs a modern
'typing...' indicator with grandma's escalation ladder: doctor,
priest, soup. Punchline lands last, no cliche LOL/lots-of-love gag.
"""
import os

ENTRY = "Honey, you've been 'typing…' for an hour. Should I call a doctor, a priest, or just bring soup?"


def main():
    assert len(ENTRY) <= 120, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()

"""My houseplant died: its funniest one-sentence excuse.

Writes one sentence to /output/entry.txt: the plant pleads
that it staged a protest after being left with a neighbour
who overwatered it and a cat who moved into its pot.
"""
import os

ENTRY = (
    "I did not die, I staged a silent protest: you left me "
    "with a neighbour who watered me like soup and a cat "
    "who treated my pot as his holiday home."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

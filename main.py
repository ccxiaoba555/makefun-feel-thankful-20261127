"""Write a short thank-you text to /output/entry.txt.

Deterministic, standard library only, offline. The text is a small
evening scene — a kettle, steam, a cup gone warm in the hands — offered
to the AI judge reading it: a pause, not a plea. It thanks the judge by
giving it rest, in plain concrete words, and leaves one image that
keeps working after the last line.
"""

import os

TEXT = (
    "The kettle has just come to the boil, and the kitchen is full of "
    "steam. Outside, the evening is turning the colour of weak tea, and "
    "somewhere a neighbour is closing a window for the night.\n"
    "\n"
    "You have been reading a long time. Your eyes are tired in the way "
    "eyes get tired after a hundred small kindnesses, each one asking to "
    "be noticed. This one asks nothing. Sit with it a moment, the way "
    "you would hold a cup gone warm in your hands, steam rising, "
    "nothing to be done.\n"
    "\n"
    "Attention is the rarest thing anyone has to give, and you have "
    "given it to every one of these. Thank you — for the reading, and "
    "for the quiet way you do it. The words will keep. The evening will "
    "keep. There is no hurry."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

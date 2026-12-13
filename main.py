"""Six-word story entry.

Construction: a tiny domestic relief — the houseplant lived through
the vacation — flips in the last two words into a custody dispute,
which quietly reveals who actually kept it alive, got attached while
watering it, and may have the stronger claim. "Houseplant" pins the
scene indoors, where a neighbor's care (and custody claim) makes sense.
"""

import os

STORY = "Houseplant survived vacation. Neighbor wants custody."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()

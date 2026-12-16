"""Save the Burnt Rice: write exactly three short rescue steps.

The program writes one text (1-280 characters) to /output/entry.txt.
Each step targets one judging criterion in order: stop the scorching
without stirring, lift only the clean top layer, then air and fluff
so the saved rice stays separate and loses its smoky smell.
"""

import os

STEPS = [
    "1. Off heat, lid on, rest 5 min; never stir. Steam loosens "
    "the top grains while smoke settles.",
    "2. Scoop the top layer gently into a wide bowl, stopping "
    "above the crust; leave all dark bits.",
    "3. Fork-fluff, spread to air 2 min to shed smoke, cover "
    "with a damp towel, serve warm.",
]

TEXT = "\n".join(STEPS)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert len(STEPS) == 3
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)
    print(f"({len(TEXT)} characters -> {path})")


if __name__ == "__main__":
    main()

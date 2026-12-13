"""One product review of the whole human experience, stars included."""

import os

# One-line product review of being human: a single sentence, 25 words
# or fewer, closing with a star rating. "3am" (not "3 a.m.") keeps it
# unambiguously one sentence for any naive sentence splitter.
ENTRY = "No manual, cries over sad dog videos at 3am, warranty expired at birth, snoozes the alarm daily \u2014 would not reorder, but sunsets almost redeem it. \u2605\u2605\u2606\u2606\u2606"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

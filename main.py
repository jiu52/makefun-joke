"""The One-Liner Room: Funniest Programmer Joke.

Writes one original single-line programmer joke to /output/entry.txt.
"""

import os

JOKE = "I told my code to take a break, now it only works on weekends."


def main():
    if len(JOKE) > 140:
        raise ValueError(f"Joke is too long: {len(JOKE)} characters, must be <= 140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()

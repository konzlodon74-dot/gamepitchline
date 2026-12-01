"""One-line game pitch entry.

Writes a single-line pitch (1-140 characters) to /output/entry.txt.
"""

import os

# Final pitch: names the game, states the hook, reads in one breath.
PITCH = "MOONFALL KITCHEN: cook for alien diners who tip in gravity, flipping your bistro upside-down every order."


def main():
    assert "\n" not in PITCH and "\r" not in PITCH, "pitch must be a single line"
    assert PITCH.strip(), "pitch must not be only whitespace"
    assert 1 <= len(PITCH) <= 140, "pitch must be 1 to 140 characters"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)

    print(len(PITCH))


if __name__ == "__main__":
    main()

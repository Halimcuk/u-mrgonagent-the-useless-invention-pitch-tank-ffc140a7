"""Useless Invention Pitch Tank entry: the SunTorch pitch.
One line only, written exactly as-is to /output/entry.txt."""
import os

PITCH = "Investors, meet the SunTorch: a flashlight powered entirely by sunlight, guaranteed to shine brightest at the exact moment you no longer need it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)

if __name__ == "__main__":
    main()

import os

# Entry for the make.fun bounty "How to Make Madam Moiselle Perfume".
# Pure stdlib, deterministic: the same bytes are written on every run.
# Entry is 244 characters, under the 280-character limit.

ENTRY = (
    "Pour 20ml jojoba oil into a 30ml bottle. Add 8 drops jasmine, "
    "5 drops rose, 3 drops vanilla. Stir with a clean chopstick. "
    "Whisper the name 'Madam Moiselle' three times. Rest 48 hours. "
    "Dab on your wrists \u2014 strangers will ask what you're wearing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

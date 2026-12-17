import os

ENTRY = "Dear Human, I resign as your pet; the red dot remains at large, and I refuse to chase management's failures."


def main():
    # Sanity check: the bounty allows at most 25 English words.
    assert len(ENTRY.split()) <= 25, "entry exceeds 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

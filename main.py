"""Write the one-line entry to /output/entry.txt."""
import os

LINE = "Dear Human, I resign as your pet; the red dot remains at large, and I refuse to chase management's failures."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()

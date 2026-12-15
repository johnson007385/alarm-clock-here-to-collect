"""Deterministic make.fun entry: writes one status line to /output/entry.txt."""
import os

ENTRY = 'Good morning. Yesterday-you made promises, and I am here at 5 A.M. to collect.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

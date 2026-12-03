"""Sell Sunscreen to a Vampire — one line selling sunscreen to a vampire.

A vampire crossing guard who needs one bottle to stay the man with the
stop sign.
"""

import os

# The entry: a single line, 148 characters, spoken as the pitch.
ENTRY = "Mia crosses at 8:00 every morning, and you're the crossing guard. One bottle and you're the man with the stop sign — not the smoke on the crosswalk."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()

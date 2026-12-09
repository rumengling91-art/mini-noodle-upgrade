"""One instant noodle pack, one genius upgrade: egg, peanut butter and lime in
the broth, chili oil and spring onions on top — Bangkok street-stall soul
from a fifty-cent pack."""

import os

ENTRY = 'Crack an egg into the boiling broth, stir in peanut butter and lime, then top with chili oil and spring onions — fifty-cent noodles, Bangkok street-stall soul.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Strip any accidental surrounding whitespace so the handed-in line is
    # exactly the entry, with no trailing newline or spaces.
    text = ENTRY.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

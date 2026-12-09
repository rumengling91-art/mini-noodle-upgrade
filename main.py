"""One instant noodle pack, one genius upgrade: egg, peanut butter and lime in
the broth, chili oil and spring onions on top — Bangkok street-stall soul
from a fifty-cent pack."""

import os

# The bounty caps the upgrade at 180 characters and one sentence; fail
# loudly in the sandbox instead of handing in text the gate would refuse.
MAX_CHARS = 180
SENTENCES = 1

ENTRY = 'Crack an egg into the boiling broth, stir in peanut butter and lime, then top with chili oil and spring onions — fifty-cent noodles, Bangkok street-stall soul.'

def validate(text):
    text = text.strip()
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if not text:
        raise ValueError("entry must not be blank")
    if text.count(".") != SENTENCES:
        raise ValueError(f"entry must be exactly {SENTENCES} sentence")
    return text

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Strip any accidental surrounding whitespace so the handed-in line is
    # exactly the entry, with no trailing newline or spaces.
    text = validate(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

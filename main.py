import os

ENTRY = 'Crack an egg into the boiling broth, stir in peanut butter and lime, then top with chili oil and spring onions — fifty-cent noodles, Bangkok street-stall soul.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

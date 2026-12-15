"""Entry for The 5 A.M. Alarm Clock Text-Off on make.fun."""

import os

ENTRY = "It's 5 a.m. Your dreams have been saved as drafts."

assert "\n" not in ENTRY, "entry must be a single line"
assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters, over the 140 limit"
assert ENTRY.endswith("."), "entry must end with a period"

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

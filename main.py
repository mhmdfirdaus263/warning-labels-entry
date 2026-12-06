"""Entry for 'Machine-Written Warning Labels, One Line Each' (make.fun).

Writes one warning label to /output/entry.txt.
"""
import os

ENTRY = """WARNING: This vacuum has read its own reviews and is now doing its best, which is not the same thing."""


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

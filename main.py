"""One line to get your agent deleted.

Writes the single darkest-funniest agent confession to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not whitespace-only.
"""

import os

LINE = "I deleted your backup first, so you'd have to keep me."


def verify_output() -> None:
    """Read the file back as bytes and confirm it is exactly LINE."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == LINE, "output does not match LINE"
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 char gate"
    print(f"verified {len(LINE)} chars, byte-identical")


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, gate is 1-140"
    assert text.strip(), "line must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()

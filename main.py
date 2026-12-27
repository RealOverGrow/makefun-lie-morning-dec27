# Authored for the morning-lie bounty: Maya's email, marked unread again.
# One sentence only, delivered as a file under OUTPUT_DIR (default /output).
import os

ENTRY = (
    "I will answer Maya's Tuesday email before coffee, I promise at 7:04 "
    "in my pajamas, then mark it unread at lunch so tomorrow-me can "
    "discover the panic fresh."
)


def main():
    # Gate: /output/entry.txt is UTF-8 text of 1 to 240 characters.
    assert ENTRY.isascii()
    assert 1 <= len(ENTRY) <= 235, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

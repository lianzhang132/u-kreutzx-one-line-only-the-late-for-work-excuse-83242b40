"""One Line Only: The Late-for-Work Excuse — entry program.

Writes one line, the funniest excuse for being late to work, to
/output/entry.txt. The twist steers clear of the usual traffic,
alarm-clock and flat-tyre material: the delay is caused by a parrot.
"""
import os

LINE = (
    "My neighbour's parrot learned my ringtone and kept answering my "
    "calls, so I missed the 8:04 train."
)
MAX_CHARS = 120


def main():
    line = " ".join(LINE.split())
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "train" in line and "parrot" in line
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"wrote {len(line)} chars to entry.txt")


if __name__ == "__main__":
    main()

"""Text From Dad: writes one dad-text reply to /output/entry.txt."""

import os

LINE = "I'm outside. Been outside. Your '5 minutes' has a birthday coming up. - Dad"


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, not only white space.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

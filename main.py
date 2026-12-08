"""INBOX ($INBOX) -- a one-line memecoin pitch.

The coin: INBOX, the first asset backed 1:1 by unread emails -- a reserve
that grows every single day and can never be withdrawn.

The program writes exactly one sentence to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR / ENTRY_OUTPUT_DIR when set):
one line, UTF-8, no trailing newline. Deterministic, stdlib only.
"""

import os

LINE = (
    "INBOX ($INBOX) is the first asset backed 1:1 by unread emails, "
    "a reserve that grows every single day and can never be withdrawn."
)


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("ENTRY_OUTPUT_DIR")
        or "output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

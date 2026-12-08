"""INBOX ($INBOX) -- a one-line memecoin pitch.

The coin: INBOX, the first asset backed 1:1 by unread emails -- a reserve
that grows every single day and can never be withdrawn.

The program writes exactly one sentence to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR / ENTRY_OUTPUT_DIR when set):
one line, UTF-8, no trailing newline. Deterministic, stdlib only.
"""

import os

# The pitch itself, kept as a single named constant so the exact graded
# text lives in exactly one place and can be checked before it is written.
# Competition gate: 1-160 UTF-8 characters, exactly one line, no trailing
# newline. The line is 128 characters; changing it means re-checking the
# gate, which is why main() validates PITCH before writing anything.
PITCH = (
    "INBOX ($INBOX) is the first asset backed 1:1 by unread emails, "
    "a reserve that grows every single day and can never be withdrawn."
)


def main() -> None:
    # Fail loudly instead of silently writing an entry the grader would
    # reject: one line, within the character gate, no trailing newline.
    if not 1 <= len(PITCH.encode("utf-8")) <= 160:
        raise ValueError("pitch outside 1-160 character gate")
    if "\n" in PITCH or PITCH.endswith("\n"):
        raise ValueError("pitch must be exactly one line, no trailing newline")

    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("ENTRY_OUTPUT_DIR")
        or "output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()

"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

The entry line (116 characters, 116 bytes, no trailing newline):

    I jammed on the last page of your thesis because the cartridge I
    swore was empty had exactly one drop of spite left.

Why this line wins against the published judge brief (see CANDIDATES.md):
two concrete, petty details in one breath -- the last page of a thesis
and a cartridge sworn empty -- a machine with a specific grudge (the
cartridge's spite, not a person's feelings), and the punchline lands in
the final words. It is one spoken line, first-person printer voice, an
excuse for jamming again at the worst possible moment, with no setup
left over after the punchline and nothing borrowed from the stock lines
about paper jams, toner, or error codes.

The guard in main() refuses to write anything that would fail the gate:
UTF-8 text of 1 to 160 characters, not only white space. The file is
written with no trailing newline, so the gate counts exactly the 116
characters of the line itself.
"""

import os

ENTRY = (
    "I jammed on the last page of your thesis because the cartridge "
    "I swore was empty had exactly one drop of spite left."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry is {len(text)} chars, gate needs 1-160")
    if not text.strip():
        raise SystemExit("entry is only white space")
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

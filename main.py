"""Entry for The Funniest Thing Your Phone Would Say.

A one-liner in the phone's own voice, written to /output/entry.txt.
One concrete object (fourteen thousand stored photos) carries two beats:
the archive nobody revisits, and the phone recast as a shoebox.
The entry stays inside the 1-200 character gate.
"""
import os

TEXT = "I hold fourteen thousand photos and my owner has looked at nine of them, so at this point I'm less a phone and more a very expensive shoebox."


def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(TEXT)


if __name__ == '__main__':
    main()

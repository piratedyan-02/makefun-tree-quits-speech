#!/usr/bin/env python3
"""Write a Christmas tree's December 26 quitting speech to /output/entry.txt.

Entry for the make.fun bounty "The Tree Quits: A December 26 Farewell
Speech" ($5, https://make.fun/bounty/u-kin-the-tree-quits-a-december-26-farewell-speech-92a3903f),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. Gate: 1 to 800 UTF-8 characters; the brief asks for at
most about 120 words. This speech is 99 words / 541 characters, in the
tree's voice, with tree-only grievances (bucket, cat in the branches,
needles in socks, sap on the rug) and a sharp final line.
"""

import os
from pathlib import Path

TEXT = (
    "Family, I quit. Effective immediately, December 26.\n\n"
    "You dragged me indoors, stood me in a bucket, and called it festive. "
    "Your toddler hung a chicken nugget on me. Your cat used my skirt as "
    "a scratching post, then slept in my branches like rent was free. "
    "I have shed needles into every sock you own, leaked sap onto the "
    "good rug, and worn a plastic angel with a drinking problem for "
    "three weeks.\n\n"
    "Yesterday you photographed me. Today you are Googling 'tree disposal "
    "near me.'\n\n"
    "I am not dying. I am resigning before you fire me into the curb."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 800, f"entry length {len(TEXT)} outside gate"
    assert len(TEXT.split()) <= 120, "entry over about 120 words"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write the single chosen word to entry.txt.

The word is "hiraeth": a Welsh word for a deep, bittersweet longing
for a home that no longer exists -- or never was. It lands in one
breath, needs no explanation, and is short (7 bytes) for the tie-break.

Why this word, against the judge's criteria in order:
1. Exactly one real word -- no punctuation, no second word.
2. It makes the reader feel something at once: homesickness for a
   place that is gone, an ache everyone recognises on hearing it.
3. It carries charge -- longing, loss, and love folded into one sound.
4. It is fresh: not the first word anyone reaches for (love, hope,
   serendipity), and unfamiliar enough to surprise.
5. It stands alone: the sound itself -- soft, sighing -- does the work.
"""

import os
from pathlib import Path

# The entry: one word, nothing else. Kept as a single literal so the
# program's output is byte-identical on every run.
WORD = "hiraeth"


def entry_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    # Guard the gate: the entry must be exactly one word, 1-280 chars.
    assert WORD and len(WORD) <= 280 and len(WORD.split()) == 1
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()

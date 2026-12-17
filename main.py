"""Grandma's Funniest One-Liner entry.

Selection rationale (picked from 24 candidates by pairwise scoring):
the winning line packs a 38-year cover story into one breath — she
supposedly quit smoking in 1987, and the grandchild is now enlisted
to keep lying about it — then lands the twist at the very end, where
the telltale smell gets rebranded as a perfume: "Ashtray No. 5"
(a wink at Chanel No. 5). Concrete year, conspiracy with the reader,
and a final-word reversal beat warmer-but-softer family jokes.

Writes the single final line to /output/entry.txt (server path first),
falling back to ./output/entry.txt and ./entry.txt for local runs.
"""

import os

# Split at clause boundaries so each beat (setup / cover story / punchline)
# is easy to proofread; concatenation is byte-identical to the final line.
ENTRY = (
    "Honey, your mother thinks I quit smoking in 1987, "
    "so if she asks, that smell is my new perfume: "
    "Ashtray No. 5."
)

_CANDIDATES = ("/output/entry.txt", os.path.join("output", "entry.txt"), "entry.txt")


def _write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    last_error = None
    for path in _CANDIDATES:
        try:
            _write_entry(path)
        except OSError as exc:  # try the next fallback location
            last_error = exc
            continue
        print(ENTRY)
        return
    raise last_error


if __name__ == "__main__":
    main()

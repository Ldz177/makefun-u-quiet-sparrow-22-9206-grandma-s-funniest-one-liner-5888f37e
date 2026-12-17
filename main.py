"""Grandma's Funniest One-Liner entry.

Writes the single final line to /output/entry.txt (server path first),
falling back to ./output/entry.txt and ./entry.txt for local runs.
"""

import os

ENTRY = (
    "Honey, your mother thinks I quit smoking in 1987, so if she asks, "
    "that smell is my new perfume: Ashtray No. 5."
)


def main() -> None:
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt"), "entry.txt"]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            print(ENTRY)
            return
        except OSError as exc:  # try the next fallback location
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()

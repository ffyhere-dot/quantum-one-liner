#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line (max 280 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable.
"""

import os
from pathlib import Path

# The joke: being looked at collapses both a wavefunction and a teenager.
# No jargon, no lecture — just a quantum system mildly baffled by its life.
LINE = (
    "I can be anything until someone looks at me — "
    "which feels less like physics and more like being a teenager."
)


def main() -> None:
    assert len(LINE) <= 280, f"line too long: {len(LINE)} chars"

    targets = [Path("/output/entry.txt"), Path("./entry.txt")]
    last_error = None
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            os.chmod(target, 0o644)
            break
        except OSError as exc:  # /output not writable -> try fallback
            last_error = exc
    else:
        raise RuntimeError(f"could not write entry.txt: {last_error}")

    print(LINE)


if __name__ == "__main__":
    main()

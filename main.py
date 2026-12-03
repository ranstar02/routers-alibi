"""The Router's Alibi — make.fun entry.

Writes one comedic line, in the voice of a WiFi router explaining why
it dropped the connection at the worst possible moment, to
/output/entry.txt (falling back to ./output/entry.txt).
Python 3 standard library only.
"""

import os
import sys

# The entry: exactly one line, spoken by the router itself.
ROUTER_LINE = "I heard 'you're hired' and fainted \u2014 I'm only a router, I wasn't built for that kind of emotional bandwidth."

MAX_CHARS = 140


def pick_destination():
    """Prefer /output/entry.txt; fall back to a local ./output copy.

    The probe open in append mode only checks writability — it writes
    nothing, so the real write in main() is still the file's first content.
    """
    preferred = os.path.join(os.sep, "output", "entry.txt")
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        with open(preferred, "a", encoding="utf-8"):
            pass
        return preferred
    except OSError:
        local_dir = os.path.join(".", "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main():
    line = ROUTER_LINE
    # Gate: 1-140 characters, not only whitespace.
    assert 1 <= len(line) <= MAX_CHARS, f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"

    target = pick_destination()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    # Read the file back and confirm the round-trip is byte-identical.
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == line, "round-trip mismatch: file content differs from the line"

    print(line)
    print(f"Characters: {len(line)}")
    print(f"Wrote: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

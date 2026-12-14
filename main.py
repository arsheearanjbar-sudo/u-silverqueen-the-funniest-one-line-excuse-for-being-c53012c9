"""Write a one-line excuse for being late.

Joke structure
--------------
Setup: the neighbour knocked to borrow sugar -- an ordinary, believable,
small errand that should take seconds.

Twist: instead of taking the sugar and leaving, she stayed to explain
why she doesn't eat sugar anymore. The errand contradicts itself: she
came to get the very thing she then lectured against.

Paradox / payoff: the delay was not the request but the lecture that
made it pointless -- she knocked for sugar, then talked herself out
of wanting it, at length. The longer she explained, the later the
speaker became, and the less sense her knock ever made.
"""

from pathlib import Path


LINE = (
    "Sorry I'm late — my neighbour knocked to borrow sugar, "
    "then stayed to explain why she doesn't eat sugar anymore."
)


def validate(line: str) -> None:
    """Ensure the excuse is a single line of 1-140 characters.

    Rejects line breaks and tabs (tabs would render as uneven spacing
    in a one-line entry) and reports the offending character clearly.
    """
    for char, name in (("\n", "newline"), ("\r", "carriage return"), ("\t", "tab")):
        if char in line:
            raise ValueError(
                f"Excuse must be a single line without tabs; found a {name}."
            )
    if not 1 <= len(line) <= 140:
        raise ValueError(
            f"Excuse must be 1-140 characters, got {len(line)}."
        )


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, falling back to ./output."""
    candidates = [Path("/output/entry.txt"), Path("./output/entry.txt")]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError as exc:
            last_error = exc
    raise OSError(f"Could not write entry.txt: {last_error}")


def main() -> None:
    validate(LINE)
    written_to = write_entry(LINE)
    # Re-read and verify the file contains exactly the intended line.
    read_back = written_to.read_text(encoding="utf-8")
    if read_back != LINE:
        raise RuntimeError(
            f"Verification failed: wrote {LINE!r}, read {read_back!r}."
        )
    validate(read_back)
    print(read_back)


if __name__ == "__main__":
    main()

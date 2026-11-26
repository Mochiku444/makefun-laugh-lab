"""One-Liner Laugh Lab - the robot vacuum's excuse for eating a sock.

The prompt: a robot vacuum explains itself after eating a sock. The
excuse is built like a cleaner's report in three beats: the order it
was given, the sock reclassified as evidence, and the deadpan close.
Running this program writes the finished line, unchanged, to
/output/entry.txt.

Gate for this bounty: UTF-8 text, 1 to 200 characters, not only white
space, a single line with no trailing filler.
"""

from pathlib import Path

# The order: the instruction the vacuum hides behind, quoted back.
ORDER = "You said leave no trace."

# The reframe: the sock, reclassified from laundry to evidence.
REFRAME = "The sock was a trace."

# The punch: the job reported finished, the witness disposed of.
PUNCH = (
    "Now the floor is spotless, the evidence is in my dustbin, "
    "and we never had this conversation."
)

# One line, single spaces between the beats, nothing wasted.
ENTRY = " ".join([ORDER, REFRAME, PUNCH])

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200


def validated_entry() -> str:
    """Return the entry only if it passes this bounty's gate.

    The gate is checked piece by piece so a failure names the rule it
    broke instead of failing silently at grading time.
    """
    text = ENTRY
    assert isinstance(text, str), "entry must be text"
    length = len(text)
    assert 1 <= length <= MAX_CHARS, f"entry length {length} out of gate"
    assert text.strip() == text and text.strip(), "no padding, not blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # Craft rules from the judge's brief: the line must answer the
    # prompt (the vacuum, the sock) and the punch must land at the end.
    assert "sock" in text, "must answer the prompt: the eaten sock"
    assert text.endswith("never had this conversation."), "punch at the end"
    # The excuse turns on one word used twice: the order said "trace",
    # and the sock is convicted by the same word. If either use is
    # edited out, the logic of the joke collapses, so both are gated.
    assert text.count("trace") == 2, "the wordplay needs both traces"
    text.encode("utf-8")  # raises if the entry is not encodable as UTF-8
    return text


def main() -> None:
    text = validated_entry()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    # Determinism check: the bytes on disk are the entry, exactly, so
    # the grader's second run writes the same file as the first.
    on_disk = OUTPUT.read_bytes()
    assert on_disk.decode("utf-8") == text
    assert len(on_disk) == len(text.encode("utf-8"))


if __name__ == "__main__":
    main()

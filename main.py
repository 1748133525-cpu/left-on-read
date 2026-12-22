"""Write one original funny sentence about being left on read."""

from pathlib import Path

SENTENCE = (
    "Being left on read is just my text getting a blue-tick "
    "standing ovation and then no encore."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(sentence: str) -> None:
    """Enforce the entry constraints before and after writing."""
    assert sentence == sentence.strip(), "sentence must not have surrounding whitespace"
    assert 1 <= len(sentence) <= 240, "sentence must be 1-240 characters"
    assert "\n" not in sentence and "\r" not in sentence, "sentence must be one line"


def main() -> None:
    validate(SENTENCE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE + "\n", encoding="utf-8")

    # Read back so a truncated or altered write cannot pass unnoticed.
    written = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    validate(written)
    assert written == SENTENCE

    print(SENTENCE)


if __name__ == "__main__":
    main()

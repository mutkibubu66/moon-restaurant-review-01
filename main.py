"""One-Sentence Moon Restaurant Review.

Writes a single sentence reviewing the Moon as a restaurant, as if
the writer had just eaten there, to /output/entry.txt.

Gate (per the bounty brief): one sentence, at most 240 characters.
On top of the gate, the sentence must carry all five beats of a real
review in one breath: a verdict, a complaint, a recommendation, the
atmosphere, and the bill.
"""

import os

LINE = (
    "Five stars for the view, none for the food: the Moon serves grey "
    "dust cold with literally no atmosphere, gravity the waiter drops "
    "every course, and the bill is a billion dollars a seat, yet I "
    "would book again just to eat in that silence."
)


def main() -> None:
    text = LINE
    # Gate: one sentence, 1 to 240 characters.
    assert 1 <= len(text) <= 240, f"length {len(text)} outside 1-240"
    assert text.strip(), "entry is only white space"
    # Gate: one clean line, one sentence.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "  " not in text, "entry must not contain double spaces"
    # The five review beats, each present or the sentence is not a review.
    assert "Five stars" in text, "entry must give a verdict"
    assert "grey dust cold" in text, "entry must complain about the food"
    assert "no atmosphere" in text, "entry must cover the atmosphere"
    assert "billion dollars a seat" in text, "entry must cover the bill"
    assert "book again" in text, "entry must give a recommendation"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated line"


if __name__ == "__main__":
    main()

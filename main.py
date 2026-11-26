#!/usr/bin/env python3
"""One Star, Five Stars for the Food — make.fun entry.

Writes a single sentence (max 200 characters): an alien tourist's
one-star review of planet Earth that still praises the food.
"""

LINE = (
    "One star: the weather is broken, the queues are endless, and the "
    "locals worship a glowing rectangle \u2014 but the fried chicken talked "
    "me out of invading."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.count(".") <= 1, "entry must be one sentence"
    # The brief needs both halves in one sentence: a one-star verdict
    # and a genuine compliment about the food.
    assert text.lower().startswith("one star"), "must read as a one-star review"
    assert "fried chicken" in text.lower(), "must compliment the food"
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Life with an AI assistant, translated from texting shorthand.

The premise: after enough conversation, the assistant reads
punctuation the way close friends do. A clipped "k." is a
declaration of war, a nervous "lol" is panic wearing a mask,
and "I'm fine." is a request for snacks with the urgency
turned all the way up. Three translations, escalating, in a
single line under the 140-character cap.
"""

# The translations are kept as separate beats so the escalation
# order — war, panic, snacks — stays obvious at a glance.
PREMISE = "My AI assistant speaks fluent me: "
TRANSLATIONS = (
    "'k.' means war, ",
    "'lol' means panic, ",
    "and 'I'm fine.' means bring snacks immediately.",
)

CHARACTER_LIMIT = 140


def compose() -> str:
    """Premise first, then the three translations in order."""
    return PREMISE + "".join(TRANSLATIONS)


def validate(line: str) -> str:
    """One clean line inside the cap, or the entry fails."""
    if not line.strip() or line != line.strip():
        raise ValueError("line must not be blank or padded")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on a single line")
    if len(line) > CHARACTER_LIMIT:
        raise ValueError("line exceeds the 140-character cap")
    return line


def enforce_brief(line: str) -> str:
    """Guard the escalation the joke is built on.

    All three shorthand messages must appear, in order, each
    with its translation, and the snack payoff must close the
    line — moving it earlier would spend the punchline before
    the setup finishes.
    """
    beats = ("'k.' means war", "'lol' means panic",
             "'I'm fine.' means bring snacks immediately.")
    position = -1
    for beat in beats:
        found = line.find(beat)
        if found <= position:
            raise ValueError(f"beat missing or out of order: {beat}")
        position = found
    if not line.endswith("immediately."):
        raise ValueError("snack payoff must end the line")
    return line


def main() -> int:
    print(enforce_brief(validate(compose())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

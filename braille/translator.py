
"""Translate supported English text into six-dot Braille cells."""

from typing import TypeAlias

from braille.mappings import (
    BrailleCell,
    CONTRACTION_MAP,
    LETTER_MAP,
    NUMBER_MAP,
    NUMBER_SIGN,
    PUNCTUATION_MAP,
    NUMERIC_MODE_PUNCTUATION,
)

BrailleOutput: TypeAlias = list[BrailleCell | None]


def _translate_word(word: str) -> list[BrailleCell]:
    """Translate one word, including punctuation and whole-word contractions."""

    prefix: list[str] = []
    suffix: list[str] = []
    core = word.lower()

    while core and core[0] in PUNCTUATION_MAP:
        prefix.append(core[0])
        core = core[1:]

    while core and core[-1] in PUNCTUATION_MAP:
        suffix.insert(0, core[-1])
        core = core[:-1]

    translated: list[BrailleCell] = [
        PUNCTUATION_MAP[mark] for mark in prefix
    ]

    if core in CONTRACTION_MAP:
        translated.append(CONTRACTION_MAP[core])
    else:
        in_number_sequence = False

        for character in core:
            if character in NUMBER_MAP:
                if not in_number_sequence:
                    translated.append(NUMBER_SIGN)

                translated.append(NUMBER_MAP[character])
                in_number_sequence = True

            elif character in LETTER_MAP:
                translated.append(LETTER_MAP[character])
                in_number_sequence = False

            elif character in PUNCTUATION_MAP:
                translated.append(PUNCTUATION_MAP[character])

                if character not in NUMERIC_MODE_PUNCTUATION:
                    in_number_sequence = False

            else:
                raise ValueError(
                    f"Unsupported character: {character!r}"
                )

    translated.extend(PUNCTUATION_MAP[mark] for mark in suffix)

    return translated


def translate_text(text: str) -> BrailleOutput:
    """Translate text into Braille cells.

    Words are separated by a single None marker. Consecutive whitespace
    characters are treated as one word separator.
    """

    if not isinstance(text, str):
        raise TypeError("text must be a string")

    words = text.split()
    translated: BrailleOutput = []

    for index, word in enumerate(words):
        if index > 0:
            translated.append(None)

        translated.extend(_translate_word(word))

    return translated

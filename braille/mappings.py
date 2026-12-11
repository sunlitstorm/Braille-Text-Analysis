
"""Braille cell mappings for the supported English translation subset.

Each cell stores six dot values in reading order:
dots 1, 2, 3, 4, 5, 6.
"""

from types import MappingProxyType
from typing import Final, Mapping, TypeAlias

BrailleCell: TypeAlias = tuple[int, int, int, int, int, int]

LETTER_MAP: Final[Mapping[str, BrailleCell]] = MappingProxyType({
    "a": (1, 0, 0, 0, 0, 0),
    "b": (1, 1, 0, 0, 0, 0),
    "c": (1, 0, 0, 1, 0, 0),
    "d": (1, 0, 0, 1, 1, 0),
    "e": (1, 0, 0, 0, 1, 0),
    "f": (1, 1, 0, 1, 0, 0),
    "g": (1, 1, 0, 1, 1, 0),
    "h": (1, 1, 0, 0, 1, 0),
    "i": (0, 1, 0, 1, 0, 0),
    "j": (0, 1, 0, 1, 1, 0),
    "k": (1, 0, 1, 0, 0, 0),
    "l": (1, 1, 1, 0, 0, 0),
    "m": (1, 0, 1, 1, 0, 0),
    "n": (1, 0, 1, 1, 1, 0),
    "o": (1, 0, 1, 0, 1, 0),
    "p": (1, 1, 1, 1, 0, 0),
    "q": (1, 1, 1, 1, 1, 0),
    "r": (1, 1, 1, 0, 1, 0),
    "s": (0, 1, 1, 1, 0, 0),
    "t": (0, 1, 1, 1, 1, 0),
    "u": (1, 0, 1, 0, 0, 1),
    "v": (1, 1, 1, 0, 0, 1),
    "w": (0, 1, 0, 1, 1, 1),
    "x": (1, 0, 1, 1, 0, 1),
    "y": (1, 0, 1, 1, 1, 1),
    "z": (1, 0, 1, 0, 1, 1),
})

NUMBER_SIGN: Final[BrailleCell] = (0, 0, 1, 1, 1, 1)

NUMBER_MAP: Final[Mapping[str, BrailleCell]] = MappingProxyType({
    "1": LETTER_MAP["a"],
    "2": LETTER_MAP["b"],
    "3": LETTER_MAP["c"],
    "4": LETTER_MAP["d"],
    "5": LETTER_MAP["e"],
    "6": LETTER_MAP["f"],
    "7": LETTER_MAP["g"],
    "8": LETTER_MAP["h"],
    "9": LETTER_MAP["i"],
    "0": LETTER_MAP["j"],
})

PUNCTUATION_MAP: Final[Mapping[str, BrailleCell]] = MappingProxyType({
    ".": (0, 1, 0, 0, 1, 1),
    "?": (0, 1, 1, 0, 0, 1),
    "!": (0, 1, 1, 0, 1, 0),
    ",": (0, 1, 0, 0, 0, 0),
    ";": (0, 1, 1, 0, 0, 0),
    ":": (0, 1, 0, 0, 1, 0),
    "(": (0, 1, 1, 0, 1, 1),
    ")": (0, 1, 1, 0, 1, 1),
})

NUMERIC_MODE_PUNCTUATION: Final[frozenset[str]] = frozenset({
    ",",
    ".",
})

CONTRACTION_MAP: Final[Mapping[str, BrailleCell]] = MappingProxyType({
    "but": LETTER_MAP["b"],
    "can": LETTER_MAP["c"],
    "do": LETTER_MAP["d"],
    "every": LETTER_MAP["e"],
    "from": LETTER_MAP["f"],
    "go": LETTER_MAP["g"],
    "have": LETTER_MAP["h"],
    "just": LETTER_MAP["j"],
    "knowledge": LETTER_MAP["k"],
    "like": LETTER_MAP["l"],
    "more": LETTER_MAP["m"],
    "not": LETTER_MAP["n"],
    "people": LETTER_MAP["p"],
    "quite": LETTER_MAP["q"],
    "rather": LETTER_MAP["r"],
    "so": LETTER_MAP["s"],
    "that": LETTER_MAP["t"],
    "us": LETTER_MAP["u"],
    "very": LETTER_MAP["v"],
    "it": LETTER_MAP["x"],
    "you": LETTER_MAP["y"],
    "as": LETTER_MAP["z"],
    "will": LETTER_MAP["w"],
})

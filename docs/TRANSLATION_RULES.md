# Translation Rules

## 1. Overview

The Python translation engine converts supported English text into six-dot Braille cells.

Each cell is represented by a tuple of six binary values corresponding to Braille dots 1 through 6.

A value of `1` represents a raised dot, while `0` represents an unraised dot.

## 2. Letter mapping

The translator supports all 26 lowercase English letters.

Uppercase input is converted to lowercase before translation. Capitalization is not currently represented in the Braille output.

## 3. Number mapping

Numbers use the Braille number sign followed by the corresponding letter patterns.

| Digit | Letter pattern |
|---|---|
| 1 | a |
| 2 | b |
| 3 | c |
| 4 | d |
| 5 | e |
| 6 | f |
| 7 | g |
| 8 | h |
| 9 | i |
| 0 | j |

The number sign is inserted at the beginning of a numeric sequence.

The translator maintains numeric mode across commas and periods. For example, sequences such as `3,500` and `8.93` retain numeric mode after the separator.

Letters and punctuation other than commas and periods end numeric mode.

## 4. Punctuation

The Python implementation currently supports the following punctuation marks:

| Character | Raised dots |
|---|---|
| `.` | 2, 5, 6 |
| `?` | 2, 3, 6 |
| `!` | 2, 3, 5 |
| `,` | 2 |
| `;` | 2, 3 |
| `:` | 2, 5 |
| `(` | 2, 3, 5, 6 |
| `)` | 2, 3, 5, 6 |

Leading and trailing punctuation is processed separately from the main word content. This allows supported punctuation to appear around whole-word contractions.

Parentheses currently use the same Braille cell for opening and closing marks.

## 5. Whole-word contractions

The translator supports a defined set of whole-word contractions.

These words are represented using a single Braille cell:

| Word | Cell represented by |
|---|---|
| but | b |
| can | c |
| do | d |
| every | e |
| from | f |
| go | g |
| have | h |
| just | j |
| knowledge | k |
| like | l |
| more | m |
| not | n |
| people | p |
| quite | q |
| rather | r |
| so | s |
| that | t |
| us | u |
| very | v |
| it | x |
| you | y |
| as | z |
| will | w |

Contraction matching is case-insensitive and occurs only when the complete word matches an entry in the contraction mapping.

For example, `but` is translated as a whole-word contraction, while a word that merely contains the letters `but` is translated character by character.

This is a simplified implementation of whole-word contraction support, not a complete contextual UEB contraction engine.

## 6. Word boundaries and whitespace

The translator uses whitespace to separate words.

Consecutive spaces, tabs, and newline characters are treated as a single word boundary.

Word boundaries are represented internally by `None` values in the translated sequence. The renderer displays these boundaries as spaces between Braille cells.

Empty input produces an empty translation.

## 7. Unsupported input

Characters without a defined mapping are rejected.

The translator raises a `ValueError` identifying the unsupported character rather than silently passing it through or producing an incorrect Braille cell.

The translation function also checks that its input is a string and raises a `TypeError` for other input types.

## 8. Current limitations

The implementation does not yet provide complete UEB translation.

Known limitations include:

- No capitalization indicators.
- No full contextual contraction rules.
- No passage-level formatting.
- A limited punctuation mapping.
- Simplified numeric-mode handling.
- No complete handling of all UEB symbols and formatting conventions.

The browser-based JavaScript prototype has a separate mapping and does not yet implement all the Python translation rules.

## 9. Future development

Potential improvements include:

- Expanding UEB coverage.
- Adding capitalization indicators.
- Implementing contextual contraction rules.
- Supporting additional punctuation and symbols.
- Aligning the browser prototype with the Python translation engine.
- Improving accessibility and Braille output presentation.
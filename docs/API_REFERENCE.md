
# Python API Reference

This document describes the public interfaces, internal translation logic, and data structures used by the Python Braille translation engine.

## 1. Translation Module

Location: `braille/translator.py`

### `translate_text(text: str) -> BrailleOutput`

Translates an English string into a sequence of six-dot Braille cells.

**Parameters**
- `text`: The input string to translate.

**Returns**

A list containing:
- Six-element tuples representing Braille cells.
- `None` values representing word boundaries.

**Behavior**
- Converts uppercase letters to lowercase.
- Normalizes consecutive whitespace into a single word boundary.
- Translates supported letters, numbers, punctuation, and whole-word contractions.
- Preserves numeric mode across commas and decimal points within numeric sequences.
- Returns an empty list when the input is empty or contains only whitespace.

**Errors**
- `TypeError`: Raised when the input is not a string.
- `ValueError`: Raised when an unsupported character is encountered.

### `_translate_word(word: str) -> list[BrailleCell]`

Internal helper that translates an individual word.

Its responsibilities include:
- Separating leading and trailing punctuation.
- Checking for supported whole-word contractions.
- Translating individual letters and digits.
- Managing numeric mode during translation.
- Raising an error for unsupported characters.

This function is an internal implementation detail rather than a public entry point.

## 2. Renderer Module

Location: `braille/renderer.py`

### `format_braille(translated_text: Sequence[BrailleCell | None]) -> str`

Converts translated Braille cells into a printable three-row representation.

**Parameters**
- `translated_text`: A sequence of Braille cells and optional word-boundary markers.

**Returns**

A string containing three rows of Braille dot representations.

**Rendering behavior**
- Raised dots are displayed as `●`.
- Unraised dots are displayed as `○`.
- Each cell is arranged in two columns and three rows.
- `None` markers create spacing between words.

## 3. Mapping Module

Location: `braille/mappings.py`

The mapping module defines the translation data used by the engine.

| Constant | Description |
|---|---|
| `LETTER_MAP` | Maps the 26 English letters to six-dot cells. |
| `NUMBER_MAP` | Maps digits to their corresponding Braille cells. |
| `NUMBER_SIGN` | Defines the numeric indicator. |
| `PUNCTUATION_MAP` | Maps supported punctuation marks. |
| `CONTRACTION_MAP` | Maps supported whole-word contractions. |
| `NUMERIC_MODE_PUNCTUATION` | Identifies punctuation that preserves numeric mode. |

The mapping dictionaries use `MappingProxyType` to prevent modification after initialization.

## 4. Data Structures

### `BrailleCell`

Defined in `braille/mappings.py`:

A type alias representing a tuple of six integers.

Each position corresponds to one Braille dot:

- `1`: Raised dot.
- `0`: Unraised dot.

The tuple follows dot order 1, 2, 3, 4, 5, 6.

### `BrailleOutput`

Defined in `braille/translator.py`:

A type alias representing a list of `BrailleCell` values or `None`.

The `None` marker represents a word boundary and is not itself a Braille cell.

## 5. Example Usage

```python
from braille.translator import translate_text
from braille.renderer import format_braille

translated = translate_text("Hello world!")
output = format_braille(translated)

print(output)
```

## 6. Command-Line Interface

Location: `main.py`

Run the translator from the repository root:

```bash
python3 main.py
```

The command-line interface:
1. Prompts the user for text.
2. Passes the input to `translate_text()`.
3. Formats the resulting cells using `format_braille()`.
4. Prints the three-row Braille representation.

## 7. Testing

The translation engine is tested using Python's built-in `unittest` framework.

Run the test suite:

```bash
python3 -m unittest discover -s tests -v
```

The repository also includes a benchmark:

```bash
python3 -m benchmarks.benchmark_translation
```

See [Architecture](ARCHITECTURE.md), [Translation Rules](TRANSLATION_RULES.md), and [Benchmarks](BENCHMARKS.md) for additional details.

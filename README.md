# Braille Text Analysis

A rule-based English-to-Braille translation system built with Python, with an accompanying HTML, CSS, and JavaScript web prototype.

The project explores how written language can be transformed into Braille through structured character mappings, numeric indicators, punctuation handling, and whole-word contractions.

## Overview

Braille Text Analysis converts supported English text into six-dot Braille representations. The Python implementation separates translation rules, mapping definitions, and output rendering into independent modules.

The project also includes an early browser-based prototype that demonstrates character-to-Braille conversion.

## Features

### Python Translation Engine

- Converts lowercase and uppercase English letters into six-dot Braille cells.
- Encodes numbers using the Braille number sign.
- Supports numeric sequences containing commas and decimal points.
- Translates supported punctuation marks.
- Recognizes a defined set of whole-word Braille contractions.
- Handles leading and trailing punctuation around supported contractions.
- Normalizes consecutive whitespace into word boundaries.
- Raises errors for unsupported characters and invalid input types.

### Braille Rendering

The renderer converts six-dot cell representations into three rows of printable Braille dots.

Each cell is represented internally by an immutable six-element tuple corresponding to Braille dots 1 through 6.

### Web Prototype

The repository includes an HTML, CSS, and JavaScript prototype with:

- Text input for English characters.
- Character-to-Braille conversion.
- Unicode Braille output.
- A simple browser-based interface.

The browser prototype currently uses its own character mappings and does not yet implement all the translation rules available in Python.

## Project Structure

```text
Braille-Text-Analysis/
├── braille/
│   ├── __init__.py
│   ├── mappings.py
│   ├── translator.py
│   └── renderer.py
├── tests/
│   └── test_translator.py
├── main.py
├── index.html
├── script.js
├── style.css
└── README.md
```

### Architecture

| Module | Responsibility |
|---|---|
| `mappings.py` | Defines Braille cells, letters, numbers, punctuation, and contractions. |
| `translator.py` | Applies translation rules and produces a sequence of Braille cells. |
| `renderer.py` | Formats Braille cells into printable three-row output. |
| `main.py` | Provides the command-line interface. |
| `tests/` | Verifies translation and rendering behavior. |

### Technical Documentation

- [Python API Reference](docs/API_REFERENCE.md): Functions, parameters, return types, data structures, and error behavior.
- [Architecture](docs/ARCHITECTURE.md): Module responsibilities and system design.
- [Translation Rules](docs/TRANSLATION_RULES.md): Supported characters, numbers, punctuation, and contractions.
- [Benchmarks](docs/BENCHMARKS.md): Benchmark methodology and measured performance.
- [Web Prototype](docs/WEB_PROTOTYPE.md): Browser implementation, setup, and limitations.

## Getting Started

### Requirements

- Python 3.10 or newer.
- Git (for cloning the repository).

The Python implementation uses the standard library and does not require third-party packages.

### Installation

Clone the repository:

```bash
git clone https://github.com/sunlitstorm/Braille-Text-Analysis.git
```

Navigate into the project:

```bash
cd Braille-Text-Analysis
```

### Run the Python Translator

```bash
python3 main.py
```

Enter text when prompted.


## Example

Running `python3 main.py` with the input `Hello world!` produces:

```text
○ ●○ ●○ ●○ ●○  ○● ●○ ●○ ●○ ●● ○○
●● ○● ●○ ●○ ○●  ●● ○● ●● ●○ ○● ●●
○○ ○○ ●○ ●○ ●○  ○● ●○ ●○ ●○ ○○ ●○
```

The program displays the translated text as three rows of Braille dot patterns.

### Run the Tests

```bash
python3 -m unittest discover -s tests -v
```

The test suite covers character translation, numbers, punctuation, contractions, whitespace handling, input validation, and rendering.

## Translation Scope

This project implements a defined subset of English Braille rules inspired by Unified English Braille (UEB).

It currently supports:

- The English alphabet.
- Numeric indicators and digit sequences.
- Selected punctuation.
- A limited set of whole-word contractions.

It is not a complete UEB translator. Advanced contraction rules, capitalization indicators, passage-level formatting, and broader contextual translation rules are outside the current implementation.

## Technology Stack

**Backend / Core Logic**
- Python
- Python `unittest`

**Frontend Prototype**
- HTML
- CSS
- JavaScript

**Version Control**
- Git
- GitHub



## Running the Web Prototype

The repository includes a browser-based Braille translator built with HTML, CSS, and JavaScript.

No installation or additional dependencies are required.

### Option 1: Open in a browser

1. Clone the repository.
2. Navigate to the project directory.
3. Open `index.html` in your browser.

On macOS, you can also run:

```bash
open index.html
```

### Option 2: Use Visual Studio Code

1. Open the repository in VS Code.
2. Install the Live Server extension.
3. Right-click `index.html`.
4. Select **Open with Live Server**.

Enter text into the input area and select **Translate** to view the Braille output.

For implementation details and supported features, see [Web Prototype Documentation](docs/WEB_PROTOTYPE.md).

## Future Development

Planned improvements include:

- Expanded UEB translation support.
- Capitalization indicators and contextual translation rules.
- Improved Unicode Braille rendering.
- Consistent translation behavior between Python and JavaScript.
- A more accessible and interactive browser interface.
- Automated testing through GitHub Actions.

## Author

**Grace Sibusiso Ndlovu**

[GitHub Profile](https://github.com/sunlitstorm)
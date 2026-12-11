# Braille Text Analysis

[![Tests](https://github.com/sunlitstorm/Braille-Text-Analysis/actions/workflows/tests.yml/badge.svg)](https://github.com/sunlitstorm/Braille-Text-Analysis/actions/workflows/tests.yml)

A rule-based English-to-Braille translation system built with Python, with a Flask-powered web interface.

The project explores how written language can be transformed into Braille through structured character mappings, numeric indicators, punctuation handling, and whole-word contractions.

## Web Application Preview

![Braille Text Analysis web application](screenshots/braille-web-app.png)

## Overview

Braille Text Analysis converts supported English text into six-dot Braille representations. The Python implementation separates translation rules, mapping definitions, and output rendering into independent modules.

A Flask API connects the translation engine to a browser-based interface, allowing users to enter text and explore its Braille representation visually.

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

- Represents each Braille cell as an immutable six-element tuple.
- Converts cells into three rows of printable Braille dots.
- Preserves word boundaries between translated cells.

### Web Application

- Flask-powered backend connected to the Python translation engine.
- Text input and character counting.
- Visual six-dot Braille cell rendering.
- Unicode Braille output.
- Copy and clear functionality.
- Responsive interface with a cream and brown visual theme.
- API error handling for unsupported input.

## Project Structure

```text
Braille-Text-Analysis/
├── .github/
│   └── workflows/
│       └── tests.yml
├── braille/
│   ├── __init__.py
│   ├── mappings.py
│   ├── translator.py
│   └── renderer.py
├── benchmarks/
│   ├── __init__.py
│   └── benchmark_translation.py
├── docs/
│   ├── API_REFERENCE.md
│   ├── ARCHITECTURE.md
│   ├── BENCHMARKS.md
│   ├── TRANSLATION_RULES.md
│   └── WEB_PROTOTYPE.md
├── tests/
│   └── test_translator.py
├── app.py
├── main.py
├── index.html
├── script.js
├── style.css
├── requirements.txt
└── README.md
```

### Architecture

| Module | Responsibility |
|---|---|
| `mappings.py` | Defines Braille cells, letters, numbers, punctuation, and contractions. |
| `translator.py` | Applies translation rules and produces a sequence of Braille cells. |
| `renderer.py` | Formats Braille cells into printable three-row output. |
| `main.py` | Provides the command-line interface. |
| `app.py` | Runs the Flask application and exposes the translation API. |
| `index.html` | Defines the web interface structure. |
| `style.css` | Handles layout, styling, and responsive design. |
| `script.js` | Sends translation requests, renders Braille cells, and handles interface interactions. |
| `tests/` | Verifies translation and rendering behavior. |
| `benchmarks/` | Contains translation performance benchmarks. |
| `.github/workflows/` | Runs automated tests through GitHub Actions. |

### Technical Documentation

- [Python API Reference](docs/API_REFERENCE.md): Functions, parameters, return types, data structures, and error behavior.
- [Architecture](docs/ARCHITECTURE.md): Module responsibilities and system design.
- [Translation Rules](docs/TRANSLATION_RULES.md): Supported characters, numbers, punctuation, and contractions.
- [Benchmarks](docs/BENCHMARKS.md): Benchmark methodology and measured performance.
- [Web Prototype](docs/WEB_PROTOTYPE.md): Browser implementation, API setup, and limitations.

## Getting Started

### Requirements

- Python 3.10 or newer.
- Git.
- Flask (for the web application).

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

### Run the Tests

```bash
python3 -m unittest discover -s tests -v
```

The test suite covers character translation, numbers, punctuation, contractions, whitespace handling, input validation, and rendering.

## Running the Web Application

Install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start the Flask application:

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

The Flask API accepts text through `POST /api/translate` and returns the translated Braille cells as structured JSON data.

The browser interface uses the API response to render the six-dot cells and Unicode Braille output. Translation rules remain centralized in the Python engine.

For more implementation details, see [Web Prototype Documentation](docs/WEB_PROTOTYPE.md).

## Example

Running `python3 main.py` with the input `Hello world!` produces:

```text
○ ●○ ●○ ●○ ●○  ○● ●○ ●○ ●○ ●● ○○
●● ○● ●○ ●○ ○●  ●● ○● ●● ●○ ○● ●●
○○ ○○ ●○ ●○ ●○  ○● ●○ ●○ ●○ ○○ ●○
```

The program displays the translated text as three rows of Braille dot patterns.

## Translation Scope

This project implements a defined subset of English Braille rules inspired by Unified English Braille (UEB).

It currently supports:

- The English alphabet.
- Numeric indicators and digit sequences.
- Selected punctuation.
- A limited set of whole-word contractions.

It is not a complete UEB translator. Advanced contraction rules, capitalization indicators, passage-level formatting, and broader contextual translation rules are outside the current implementation.

## Technology Stack

**Backend and Core Logic**
- Python
- Flask
- Python `unittest`

**Frontend**
- HTML
- CSS
- JavaScript

**Testing and Development**
- GitHub Actions
- Git
- GitHub

## Future Development

- [ ] Expand UEB translation support.
- [ ] Implement capitalization indicators and contextual translation rules.
- [ ] Improve Unicode Braille rendering.
- [ ] Add more interactive Braille exploration features.
- [ ] Expand automated test coverage.
- [x] Connect the web interface to the Python translation engine.
- [x] Implement a Flask API.
- [x] Set up automated testing through GitHub Actions.

## Author

**Grace Sibusiso Ndlovu**

[GitHub Profile](https://github.com/sunlitstorm)

# Web Prototype

## Overview

The web prototype provides a browser-based interface for converting text into Unicode Braille characters.

It is implemented using vanilla HTML, CSS, and JavaScript without external libraries or frameworks.

## Project Files

| File | Responsibility |
|---|---|
| `index.html` | Defines the translator interface and page structure. |
| `style.css` | Controls layout, spacing, and visual presentation. |
| `script.js` | Contains the Braille mappings and translation logic. |

## Running the Prototype

The web prototype does not require Python, package installation, or a build process.

1. Clone or download the repository.
2. Open the project directory.
3. Open `index.html` in a modern web browser.
4. Enter text in the input area.
5. Select **Translate** to display the Braille output.

Alternatively, open the project in Visual Studio Code and use the Live Server extension to serve `index.html` locally.

## Implementation

### HTML

The HTML page defines three primary interface elements:

- `inputText`: Text area where users enter text.
- Translate button: Calls the JavaScript translation function.
- `output`: Displays the resulting Braille characters.

The page loads `style.css` for presentation and `script.js` for translation behavior.

### JavaScript

The implementation uses two main components:

**`brailleMap`**

A JavaScript object mapping supported English letters, digits, punctuation, and spaces to their Unicode Braille representations.

**`translateText()`**

The translation function:

1. Reads the input from the text area.
2. Converts the input to lowercase.
3. Processes each character using `brailleMap`.
4. Preserves characters that do not have a mapping.
5. Displays the resulting string in the output element.

## Supported Features

- Case-insensitive English letter translation.
- Numeric Braille indicators.
- Common punctuation mappings.
- Space preservation.
- Unicode Braille output.

## Relationship to the Python Engine

The browser prototype and Python implementation are separate implementations within the same project.

The Python engine provides structured six-dot Braille cells, whole-word contractions, numeric-mode handling, validation, and automated unit tests.

The browser prototype uses direct character-to-Unicode mappings and currently implements a smaller feature set.

They should not be considered feature-equivalent.

## Current Limitations

- No whole-word contraction processing.
- No full contextual Unified English Braille rules.
- No capitalization indicators.
- No automated browser tests.
- The browser prototype does not share its translation logic with the Python package.

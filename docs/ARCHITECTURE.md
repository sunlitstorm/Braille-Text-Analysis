# Architecture

## Overview

Braille Text Analysis is organized into three main parts:

1. A Python translation engine.
2. A command-line interface.
3. A browser-based prototype.

The Python implementation separates Braille mappings, translation logic, and output rendering. This keeps the responsibilities of each module distinct and makes the translation engine easier to test and extend.

## Python application

### Project structure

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
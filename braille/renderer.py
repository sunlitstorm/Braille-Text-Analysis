
"""Render six-dot Braille cells as three rows of printable dots."""

from collections.abc import Sequence

from braille.mappings import BrailleCell


def format_braille(
    translated_text: Sequence[BrailleCell | None],
) -> str:
    """Format Braille cells into three printable rows.

    None represents a word boundary.
    """

    rows = [[], [], []]

    for cell in translated_text:
        if cell is None:
            for row in rows:
                row.append(" ")
            continue

        rows[0].extend(("●" if cell[0] else "○", "●" if cell[3] else "○"))
        rows[1].extend(("●" if cell[1] else "○", "●" if cell[4] else "○"))
        rows[2].extend(("●" if cell[2] else "○", "●" if cell[5] else "○"))

        for row in rows:
            row.append(" ")

    return "\n".join("".join(row).rstrip() for row in rows)

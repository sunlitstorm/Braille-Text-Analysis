
import unittest

from braille.translator import translate_text
from braille.renderer import format_braille
from braille.mappings import LETTER_MAP, NUMBER_SIGN


class TestBrailleTranslator(unittest.TestCase):

    def test_single_letter(self):
        self.assertEqual(translate_text("a"), [LETTER_MAP["a"]])

    def test_multiple_letters(self):
        self.assertEqual(
            translate_text("ab"),
            [LETTER_MAP["a"], LETTER_MAP["b"]],
        )

    def test_spaces(self):
        self.assertEqual(
            translate_text("a b"),
            [LETTER_MAP["a"], None, LETTER_MAP["b"]],
        )

    def test_repeated_whitespace(self):
        self.assertEqual(
            translate_text("a   b\nc"),
            [
                LETTER_MAP["a"],
                None,
                LETTER_MAP["b"],
                None,
                LETTER_MAP["c"],
            ],
        )

    def test_uppercase(self):
        self.assertEqual(translate_text("A"), translate_text("a"))

    def test_unsupported_character(self):
        with self.assertRaises(ValueError):
            translate_text("hello@")

    def test_renderer(self):
        self.assertEqual(
            format_braille(translate_text("a")),
            "●○\n○○\n○○",
        )

    def test_single_digit(self):
        self.assertEqual(
            translate_text("1"),
            [NUMBER_SIGN, LETTER_MAP["a"]],
        )

    def test_number_sequence(self):
        self.assertEqual(
            translate_text("123"),
            [
                NUMBER_SIGN,
                LETTER_MAP["a"],
                LETTER_MAP["b"],
                LETTER_MAP["c"],
            ],
        )

    def test_number_after_text(self):
        self.assertEqual(
            translate_text("a1"),
            [LETTER_MAP["a"], NUMBER_SIGN, LETTER_MAP["a"]],
        )

    def test_punctuation(self):
        result = translate_text("hi!")
        self.assertEqual(
            result,
            [
                LETTER_MAP["h"],
                LETTER_MAP["i"],
                (0, 1, 1, 0, 1, 0),
            ],
        )

    def test_whole_word_contraction(self):
        self.assertEqual(
            translate_text("but"),
            [LETTER_MAP["b"]],
        )

    def test_contraction_with_trailing_punctuation(self):
        self.assertEqual(
            translate_text("but,"),
            [LETTER_MAP["b"], (0, 1, 0, 0, 0, 0)],
        )

    def test_contraction_with_leading_punctuation(self):
        self.assertEqual(
            translate_text(",but"),
            [(0, 1, 0, 0, 0, 0), LETTER_MAP["b"]],
        )

    def test_contraction_inside_parentheses(self):
        parenthesis = (0, 1, 1, 0, 1, 1)
        self.assertEqual(
            translate_text("(but)"),
            [parenthesis, LETTER_MAP["b"], parenthesis],
        )

    def test_parentheses_use_the_same_cell(self):
        self.assertEqual(
            translate_text("("),
            translate_text(")"),
        )

    def test_punctuation_only(self):
        self.assertEqual(
            translate_text("?!"),
            [
                (0, 1, 1, 0, 0, 1),
                (0, 1, 1, 0, 1, 0),
            ],
        )

    def test_empty_input(self):
        self.assertEqual(translate_text(""), [])

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            translate_text(123)


    def test_number_with_comma(self):
        self.assertEqual(
            translate_text("3,500"),
            [
                (0, 0, 1, 1, 1, 1),  # Number sign
                (1, 0, 0, 1, 0, 0),  # 3
                (0, 1, 0, 0, 0, 0),  # Comma
                (1, 0, 0, 0, 1, 0),  # 5
                (0, 1, 0, 1, 1, 0),  # 0
                (0, 1, 0, 1, 1, 0),  # 0
            ]
        )

    def test_number_with_decimal(self):
        self.assertEqual(
            translate_text("8.93"),
            [
                (0, 0, 1, 1, 1, 1),  # Number sign
                (1, 1, 0, 0, 1, 0),  # 8
                (0, 1, 0, 0, 1, 1),  # Decimal point
                (0, 1, 0, 1, 0, 0),  # 9
                (1, 0, 0, 1, 0, 0),  # 3
            ]
        )


if __name__ == "__main__":
    unittest.main()

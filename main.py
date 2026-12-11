from braille.translator import translate_text
from braille.renderer import format_braille


def main():
    text = input("Enter text to translate: ")

    try:
        translated = translate_text(text)
        print("\nBraille translation:")
        print(format_braille(translated))

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
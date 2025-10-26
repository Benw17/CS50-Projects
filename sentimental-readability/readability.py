from cs50 import get_string


def main():
    paragraph = get_string("Text: ")

    word_count = word_counter(paragraph)
    char_count = char_counter(paragraph, word_count)
    sentence_count = sentence_counter(paragraph)
    level_calculator = level_calc(paragraph, word_count, char_count, sentence_count)

    if level_calculator >= 16:
        print("Grade 16+")
    elif level_calculator < 1:
        print("Before Grade 1")
    else:
        print(f"Grade {level_calculator}")


def word_counter(paragraph):
    words = paragraph.count(" ")
    words += 1

    return words


def char_counter(paragraph, words):
    char = paragraph.rstrip(",.!?")
    count = len(char)
    count = count - words

    return count


def sentence_counter(paragraph):
    sentence = paragraph.count(".")
    sentence += paragraph.count("?")
    sentence += paragraph.count("!")

    return sentence


def level_calc(paragraph, words, chars, sentences):
    L = (chars / words) * 100
    S = (sentences / words) * 100

    reading_level = int(0.0588 * L - 0.296 * S - 15.8)

    return reading_level


main()

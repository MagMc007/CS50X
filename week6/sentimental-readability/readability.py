from cs50 import get_string

def get_letters(text):
    letter_count = 0
    for i in text:
        if i.isalpha():
            letter_count += 1

    return letter_count


def get_words(text):
    text = text.split(" ")
    return len(text)


def get_sentences(text):
    sentence_count = 0
    for i in text:
        if i in [".", "!", "?"]:
            sentence_count += 1

    return sentence_count

def main():
    text = get_string("Text: ")
    l = get_letters(text)
    w = get_words(text)
    s = get_sentences(text)

    avglet = float((l / w) * 100.0)
    avgsen = float((s / w) * 100.0)
    index = 0.0588 * avglet - 0.296 * avgsen - 15.8
    if index >= 16:
        print("Grade 16+")
    elif index < 1:
        print("Before Grade 1")
    else:
        print(f"Grade {round(index)}")


if __name__ == "__main__":
    main()

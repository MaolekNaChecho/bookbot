def count_words(frankensteinbook):
    with open("books/frankenstein.txt", 'r', encoding='utf-8') as f:
        text = f.read()
        words = text.split()
        return len(words)

def count_characters(text):
    text = text.lower()
    letter_counts = {}

    for char in text:
        if char.isalpha():  # Only count letters I think...
            if char in letter_counts:
                letter_counts[char] += 1
            else:
                letter_counts[char] = 1

    return letter_counts



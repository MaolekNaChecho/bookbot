def count_words(frankenstein_book):
    with open("books/frankenstein.txt", 'r', encoding='utf-8') as c:
        text = c.read()
        words = text.split()
        return len(words)
total = count_words("books/frankenstein.txt")

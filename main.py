from stats import count_words, count_characters

with open("books/frankenstein.txt", 'r', encoding='utf-8') as f:
    content = f.read()
    print(content)

total = count_words("books/frankenstein.txt")
print(f"Found {total} total words")

char_counts = count_characters(content)
print(char_counts)



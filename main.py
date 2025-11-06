from stats import count_words

with open("books/frankenstein.txt") as f:
    content = f.read()
    print(content)

def count_words(frankenstein_book):
    with open("books/frankenstein.txt", 'r', encoding='utf-8') as c:
        text = c.read()
        words = text.split()
        return len(words)
total = count_words("books/frankenstein.txt")
print(f"Found {total} total words") 



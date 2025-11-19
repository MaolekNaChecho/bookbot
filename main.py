import sys
from stats import count_words, count_characters

# Check for at least one argument
if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)  # ✅ Exit with code 1 as expected

book_files = sys.argv[1:]
book_stats = {}

for book in book_files:
    try:
        with open(book, 'r', encoding='utf-8') as f:
            content = f.read()
            book_stats[book] = {
                "word_count": count_words(book),
                "char_count": count_characters(content)
            }

    except FileNotFoundError:
        print(f"File not found: {book}")

for book, stats in book_stats.items():
    print(f"\n📘 Stats for {book}")
    print(f"Total words: {stats['word_count']}")
    print("Character frequencies:")
    for letter, count in stats['char_count'].items():
        print(f"{letter}: {count}")


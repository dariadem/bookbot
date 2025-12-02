import sys
from stats import get_book_text, get_word_count, get_characters_count, sort_characters_count


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = get_word_count(book_text)
    characters_count = get_characters_count(book_text)
    sorted_char_count = sort_characters_count(characters_count)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")

    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")

    print("--------- Character Count -------")

    for char_record in sorted_char_count:
        if not char_record["char"].isalpha():
            continue
        print(f"{char_record["char"]}: {char_record["num"]}")

    print("============= END ===============")


main()
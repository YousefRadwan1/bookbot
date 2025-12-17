import sys

from stats import count_book_words
from stats import count_unique_characters
from stats import sort_characters_by_count

def get_book_txt(file_path):
    """Reads a text file and returns its content as a string."""
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
    return content



def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    book_content = get_book_txt(file_path)
    word_count = count_book_words(book_content)
    print("============ BOOKBOT ============")
    print(f'Analyzing book at: {file_path}')
    print("----------- Word Count ----------")
    print(f'Found {word_count} total words')
    print("-------- Character Count --------")
    unique_char_counts = count_unique_characters(book_content)
    unique_char_counts = sort_characters_by_count(unique_char_counts)
    for char, count in unique_char_counts.items():
        if char.isalpha():
            print(f"{char}: {count}")

if __name__ == '__main__':
    main()
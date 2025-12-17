def count_book_words(book_text):
    """Counts the number of words in the given book text."""
    words = book_text.split()
    return len(words)


def count_unique_characters(book_text):
    """Counts the number of each character in the given book text."""
    book_text = book_text.lower()

    unique_chars = {}
    for char in book_text:
        unique_chars[char] = unique_chars.get(char, 0) + 1
    return unique_chars


def sort_characters_by_count(char_count_dict):
    """Sorts the character count dictionary by count in descending order."""
    return dict(sorted(char_count_dict.items(), key=lambda item: item[1], reverse=True))
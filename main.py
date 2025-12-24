import sys
from stats import count_words, count_characters, sort_char_count

def get_book_text(path):
    with open(path) as f:
        file_content = f.read()
    return file_content

def print_report(count, listed_char_dirc, file_path):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    ("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    for dirc in listed_char_dirc:
        if dirc["char"].isalpha():
            print(f"{dirc["char"]}: {dirc["num"]}")
    print("============= END ===============")
    return None

def main():
    try:
        file_path = sys.argv[1] 
    except IndexError:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book = get_book_text(file_path)
    count = count_words(book)
    character_count = count_characters(book)
    char_count_dirc = sort_char_count(character_count)
    print_report(count, char_count_dirc, file_path)

main()
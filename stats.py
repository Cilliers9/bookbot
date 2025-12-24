
def count_words(book_string):
    words = book_string.split()
    return len(words)

def count_characters(book_string):
    lower_string = book_string.lower()
    chars = set(lower_string)
    char_count = {}
    for char in chars:
        char_count[char] = 0
        for c in lower_string:
            if char == c:
                char_count[char] += 1
    return char_count

def sort_on(items):
    return items["num"]

def sort_char_count(char_count):
    listed_char_dirc = []
    for char in char_count:
        char_dirc = {"char": char, "num": char_count[char]}
        listed_char_dirc.append(char_dirc)
    listed_char_dirc.sort(reverse=True, key=sort_on)
    return listed_char_dirc


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()
    

def get_word_count(str):
    return len(str.split())


def get_characters_count(str):
    characters_count = {}

    for character in str:
        ch = character.lower()
        if ch in characters_count:
            characters_count[ch] += 1
        else:
            characters_count[ch] = 1

    return characters_count


def sort_characters_count(characters_count):
    sorted = []

    for char in characters_count:
        sorted.append({
            "char": char,
            "num": characters_count[char]
        })
        
    sorted.sort(reverse=True, key=sort_on)

    return sorted


def sort_on(items):
    return items["num"]
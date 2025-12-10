def count_words(text):
    words = text.split()
    return len(words)


def count_character(text):
    character_count = {}
    for char in text:
        if char.isalpha():
            char = char.lower()
            if char in character_count:
                character_count[char] += 1
            else:
                character_count[char] = 1
    return character_count


def sort_on(dict_item):
    return dict_item["num"]


def sort_character_counts(character_dict):
    sorted_list = []
    for char, count in character_dict.items():
        sorted_list.append({"char": char, "num": count})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list

def number_of_words(book_contents):
    word_list = book_contents.split()
    return f"Found {len(word_list)} total words"

def character_count(book_contents):
    character_counts = {}
    for word in book_contents:
        for character in word:
            if character.lower() in character_counts and character != " ":
                character_counts[character.lower()] += 1
            elif character != " " and character !="":
                character_counts[character.lower()] = 1
    return character_counts

def sort_by_key(items):
    return items["num"]

def sort_character_counts(items):
    dict_list = []
    for key in items:
        dict_value = {"char": key, "num": items[key]}
        dict_list.append(dict_value)
    sorted_list = sorted(dict_list,key=lambda x: x["num"],reverse=True)
    for item in sorted_list:
        print(f"{item["char"]}:{item["num"]}")

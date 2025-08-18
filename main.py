from stats import number_of_words,character_count,sort_character_counts
import sys

def get_book_text(file_path):
    with open(file_path,encoding="utf-8") as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) <2:
        print ("To use the program, run \"python main.py [your-file-path-here]\"")
        sys.exit(1)
    book_text = get_book_text(sys.argv[1])
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(number_of_words(book_text))
    print("--------- Character Count -------")
    characters = character_count(book_text)
    sort_character_counts(characters)
    

main()
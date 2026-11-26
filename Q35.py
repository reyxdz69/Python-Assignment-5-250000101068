# Assignment 5, Question 35
# Search a file for a whole word

from file_examples import demo_directory, read_path, words_in

target = input("Whole word to search for: ").strip().casefold()
with demo_directory() as folder:
    text = read_path(folder).read_text(encoding="utf-8")
    print("Word exists:", target in words_in(text.casefold()))

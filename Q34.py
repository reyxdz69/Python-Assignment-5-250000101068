# Assignment 5, Question 34
# Count occurrences of a whole word in a file

from file_examples import demo_directory, read_path, words_in

target = input("Whole word to count: ").strip().casefold()
with demo_directory() as folder:
    text = read_path(folder).read_text(encoding="utf-8")
    count = words_in(text.casefold()).count(target)
    print(f"Occurrences of {target!r}:", count)

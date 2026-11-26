# Assignment 5, Question 36
# Find the longest word in a text file

from file_examples import demo_directory, read_path, words_in

with demo_directory() as folder:
    text = read_path(folder).read_text(encoding="utf-8")
    words = [word for word in words_in(text) if any(character.isalpha() for character in word)]
    if words:
        longest = max(words, key=len)
        print(f"Longest word: {longest} ({len(longest)} characters)")
    else:
        print("No words containing letters found.")

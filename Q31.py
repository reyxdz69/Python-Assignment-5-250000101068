# Assignment 5, Question 31
# Count the vowels in a text file

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    text = read_path(folder).read_text(encoding="utf-8")
    vowel_count = sum(character in "aeiou" for character in text.lower())
    print("English vowels:", vowel_count)

# Assignment 5, Question 33
# Count digits and special characters in a file

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    text = read_path(folder).read_text(encoding="utf-8")
    digits = 0
    special = 0
    for character in text:
        if character.isdigit():
            digits += 1
        elif not character.isalpha() and not character.isspace():
            special += 1
    print("Digits:", digits)
    print("Special characters, excluding whitespace:", special)

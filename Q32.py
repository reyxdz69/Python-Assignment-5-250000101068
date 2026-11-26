# Assignment 5, Question 32
# Count uppercase and lowercase letters in a file

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    text = read_path(folder).read_text(encoding="utf-8")
    upper = 0
    lower = 0
    for character in text:
        if character.isupper():
            upper += 1
        elif character.islower():
            lower += 1
    print("Uppercase letters:", upper)
    print("Lowercase letters:", lower)

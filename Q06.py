# Assignment 5, Question 6
# Count the characters in a text file

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    contents = read_path(folder).read_text(encoding="utf-8")
    print("Characters, including spaces and line breaks:", len(contents))

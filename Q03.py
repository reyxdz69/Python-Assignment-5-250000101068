# Assignment 5, Question 3
# Read the first ten characters

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("r", encoding="utf-8") as log:
        print("First ten characters:", repr(log.read(10)))

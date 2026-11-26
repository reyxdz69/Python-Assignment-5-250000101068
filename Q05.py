# Assignment 5, Question 5
# Read all lines with readlines()

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("r", encoding="utf-8") as log:
        lines = log.readlines()
    print("List returned by readlines():", lines)

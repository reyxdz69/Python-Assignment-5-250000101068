# Assignment 5, Question 1
# Open an existing text log in read mode

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("r", encoding="utf-8") as log:
        for line in log:
            print(line, end="")

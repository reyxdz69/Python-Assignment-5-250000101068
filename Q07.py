# Assignment 5, Question 7
# Count the lines in a text file

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("r", encoding="utf-8") as log:
        line_count = 0
        for line in log:
            line_count += 1
    print("Lines:", line_count)

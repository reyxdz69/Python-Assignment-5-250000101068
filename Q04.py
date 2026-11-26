# Assignment 5, Question 4
# Read each line with readline()

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("r", encoding="utf-8") as log:
        line_number = 1
        line = log.readline()
        while line != "":
            print(f"{line_number}: {line}", end="" if line.endswith("\n") else "\n")
            line_number += 1
            line = log.readline()

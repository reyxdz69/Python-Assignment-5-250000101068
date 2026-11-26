# Assignment 5, Question 37
# Display lines starting with a given character

from file_examples import demo_directory, read_path

initial = input("Enter one starting character: ")
if len(initial) != 1:
    print("Enter exactly one character.")
else:
    with demo_directory() as folder:
        with read_path(folder).open("r", encoding="utf-8") as log:
            for line in log:
                if line.startswith(initial):
                    print(line.rstrip("\n"))

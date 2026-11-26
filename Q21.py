# Assignment 5, Question 21
# Open a file in r mode

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("r", encoding="utf-8") as log:
        print("Mode:", log.mode)
        print("Readable:", log.readable())
        print("Writable:", log.writable())
        print("First line:", log.readline().rstrip("\n"))

# Assignment 5, Question 28
# Use seek() to move the file cursor

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("rb") as log:
        print("Before seek:", log.tell())
        log.seek(8)
        print("After seek:", log.tell())
        print("Next eight bytes:", log.read(8))

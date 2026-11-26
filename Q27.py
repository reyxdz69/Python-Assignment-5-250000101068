# Assignment 5, Question 27
# Use tell() to display the file cursor position

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("rb") as log:
        print("Initial byte position:", log.tell())
        print("Bytes read:", log.read(7))
        print("Byte position after reading:", log.tell())

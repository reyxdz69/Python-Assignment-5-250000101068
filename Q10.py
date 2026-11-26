# Assignment 5, Question 10
# Display a file in reverse line order

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    contents = read_path(folder).read_text(encoding="utf-8")
    for line in reversed(contents.splitlines()):
        print(line)

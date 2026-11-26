# Assignment 5, Question 8
# Count the whitespace-separated words in a file

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    with read_path(folder).open("r", encoding="utf-8") as log:
        word_count = 0
        for line in log:
            word_count += len(line.split())
    print("Words:", word_count)

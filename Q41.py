# Assignment 5, Question 41
# Check whether a file exists

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    path = read_path(folder)
    print("File:", path.name)
    print("An existing regular file:", path.is_file())

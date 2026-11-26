# Assignment 5, Question 47
# Check whether a path is a file or directory

import os
import sys

from file_examples import demo_directory

with demo_directory() as folder:
    path = sys.argv[1] if len(sys.argv) > 1 else folder / "campus_log.txt"
    if os.path.isfile(path):
        print("The path is a file.")
    elif os.path.isdir(path):
        print("The path is a directory.")
    elif os.path.exists(path):
        print("The path exists and has another type.")
    else:
        print("The path does not exist.")

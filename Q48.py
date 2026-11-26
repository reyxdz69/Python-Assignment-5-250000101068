# Assignment 5, Question 48
# Use os.path.exists() and os.path.getsize()

import os

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    path = read_path(folder)
    exists = os.path.exists(path)
    print("Path exists:", exists)
    if exists and os.path.isfile(path):
        print("File size:", os.path.getsize(path), "bytes")

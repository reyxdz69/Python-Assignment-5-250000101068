# Assignment 5, Question 44
# Delete an existing sample file using os

import os

from file_examples import demo_directory

with demo_directory() as folder:
    path = folder / "dispatch_log.txt"
    print("Before deletion:", path.exists())
    os.remove(path)
    print("After deletion:", path.exists())

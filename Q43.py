# Assignment 5, Question 43
# Rename an existing file using os

import os

from file_examples import demo_directory

with demo_directory() as folder:
    original = folder / "dispatch_log.txt"
    corrected = folder / "evening_dispatch.txt"

    os.rename(original, corrected)
    print("Old name exists:", original.exists())
    print("Renamed file:", corrected.name)

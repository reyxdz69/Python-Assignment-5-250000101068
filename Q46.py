# Assignment 5, Question 46
# List filenames in a directory

import os
import sys
from pathlib import Path

from file_examples import demo_directory

with demo_directory() as folder:
    directory = Path(sys.argv[1]) if len(sys.argv) > 1 else folder
    if not directory.is_dir():
        print("Select an existing directory.")
    else:
        with os.scandir(directory) as entries:
            filenames = sorted(entry.name for entry in entries if entry.is_file())

        for filename in filenames:
            print(filename)
        if not filenames:
            print("No files in this directory.")

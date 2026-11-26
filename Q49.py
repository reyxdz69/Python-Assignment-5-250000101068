# Assignment 5, Question 49
# Rename a text file, then display its contents

import os

from file_examples import demo_directory

with demo_directory() as folder:
    original = folder / "campus_log.txt"
    renamed = folder / "archived_station_log.txt"

    os.rename(original, renamed)
    print(f"{renamed.name}:")
    print(renamed.read_text(encoding="utf-8"), end="")

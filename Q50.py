# Assignment 5, Question 50
# Create, write, read, close and delete a text file

import os

from file_examples import demo_directory

with demo_directory() as folder:
    path = folder / "temporary_station_check.txt"
    with path.open("w+", encoding="utf-8") as check:
        check.write("Library roof station: battery replaced.\n")
        check.seek(0)
        print("Read back:", check.read().strip())

    print("Closed before deletion:", check.closed)
    os.remove(path)
    print("Still exists:", path.exists())

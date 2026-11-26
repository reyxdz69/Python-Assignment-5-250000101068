# Assignment 5, Question 40
# Merge two text files into a third

import sys
from pathlib import Path

from file_examples import demo_directory, output_path

with demo_directory() as folder:
    if len(sys.argv) == 1:
        first = folder / "campus_log.txt"
        second = folder / "dispatch_log.txt"
    elif len(sys.argv) == 3:
        first, second = Path(sys.argv[1]), Path(sys.argv[2])
    else:
        raise SystemExit("Usage: python Q40.py [first_file second_file]")

    first_text = first.read_text(encoding="utf-8")
    second_text = second.read_text(encoding="utf-8")
    separator = "\n" if first_text and second_text and not first_text.endswith("\n") else ""
    destination = output_path("merged_station_logs.txt")
    destination.write_text(first_text + separator + second_text, encoding="utf-8")
    print("Saved merged logs to", destination)

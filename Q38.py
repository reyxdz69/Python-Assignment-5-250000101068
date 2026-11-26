# Assignment 5, Question 38
# Write an uppercase version of a text file

from file_examples import demo_directory, output_path, read_path

with demo_directory() as folder:
    text = read_path(folder).read_text(encoding="utf-8")
    destination = output_path("campus_log_uppercase.txt")
    destination.write_text(text.upper(), encoding="utf-8")
    print("Saved uppercase text to", destination)

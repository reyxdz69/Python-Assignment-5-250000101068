# Assignment 5, Question 39
# Save a file in reverse character order

from file_examples import demo_directory, output_path, read_path

with demo_directory() as folder:
    text = read_path(folder).read_text(encoding="utf-8")
    destination = output_path("campus_log_reversed.txt")
    destination.write_text(text[::-1], encoding="utf-8")
    print("Saved reversed text to", destination)

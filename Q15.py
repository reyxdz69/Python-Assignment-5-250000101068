# Assignment 5, Question 15
# Append new text to an existing file

from file_examples import output_path

path = output_path("seal_inspections.txt")
if not path.exists():
    path.write_text("HC-118: labels printed\n", encoding="utf-8")

with path.open("a", encoding="utf-8") as inspections:
    inspections.write("HC-118: seals inspected\n")

print(f"Appended one line to {path}")

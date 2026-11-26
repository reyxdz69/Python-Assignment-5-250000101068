# Assignment 5, Question 14
# Accept text and save it to a file

from file_examples import output_path

note = input("Enter a one-line lab handover note: ")
path = output_path("handover_note.txt")
with path.open("w", encoding="utf-8") as handover:
    handover.write(note + "\n")
print("Saved your note to", path)

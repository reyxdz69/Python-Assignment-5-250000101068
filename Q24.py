# Assignment 5, Question 24
# Read and overwrite the beginning in r+ mode

from file_examples import demo_directory

with demo_directory() as folder:
    path = folder / "station_note.txt"
    path.write_text("Library: sensor ready\nNext check: 12:00\n", encoding="utf-8")

    with path.open("r+", encoding="utf-8") as note:
        print("Before:", note.readline().strip())
        note.seek(0)
        # Both labels occupy seven bytes, so the rest stays in place.
        note.write("Rooftop")
        note.seek(0)
        print("After:\n" + note.read(), end="")

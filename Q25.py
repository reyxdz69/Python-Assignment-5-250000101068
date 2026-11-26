# Assignment 5, Question 25
# Truncate, write and read back in w+ mode

from file_examples import demo_directory

with demo_directory() as folder:
    path = folder / "collection_slot.txt"
    path.write_text("Old slot: 09:00\n", encoding="utf-8")

    with path.open("w+", encoding="utf-8") as slot:
        print("Contents immediately after opening:", repr(slot.read()))
        slot.write("New slot: 10:30\n")
        slot.seek(0)
        print("Read back:", slot.read().strip())

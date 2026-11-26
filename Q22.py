# Assignment 5, Question 22
# Open a file in w mode

from file_examples import demo_directory

with demo_directory() as folder:
    path = folder / "pickup_sign.txt"
    path.write_text("Pickup desk: East Gate\n", encoding="utf-8")
    print("Old sign:", path.read_text(encoding="utf-8").strip())

    with path.open("w", encoding="utf-8") as sign:
        print("Writable:", sign.writable())
        sign.write("Pickup desk: Library entrance\n")

    print("New sign:", path.read_text(encoding="utf-8").strip())

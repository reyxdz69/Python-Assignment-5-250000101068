# Assignment 5, Question 16
# Compare write mode and append mode

from file_examples import demo_directory

with demo_directory() as folder:
    path = folder / "tool_checkout.txt"
    path.write_text("09:00 - Multimeter checked out\n", encoding="utf-8")

    with path.open("a", encoding="utf-8") as register:
        register.write("10:00 - Multimeter returned\n")
    print("After append mode:")
    print(path.read_text(encoding="utf-8"), end="")

    with path.open("w", encoding="utf-8") as register:
        register.write("11:00 - New register opened\n")
    print("After write mode:")
    print(path.read_text(encoding="utf-8"), end="")

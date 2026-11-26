# Assignment 5, Question 26
# Append and read back in a+ mode

from file_examples import demo_directory

with demo_directory() as folder:
    path = folder / "visitor_log.txt"
    path.write_text("10:00 - HeatWatch\n", encoding="utf-8")

    with path.open("a+", encoding="utf-8") as register:
        print("Read from the initial cursor position:", repr(register.read()))
        register.write("10:20 - Honey Chain\n")
        register.seek(0)
        print("Complete register:")
        print(register.read(), end="")

# Assignment 5, Question 23
# Open a file in a mode

from file_examples import demo_directory

with demo_directory() as folder:
    path = folder / "dispatch_log.txt"
    path.write_text("09:10 - First crate packed\n", encoding="utf-8")

    with path.open("a", encoding="utf-8") as log:
        print("Mode:", log.mode)
        log.write("09:25 - Second crate packed\n")

    print(path.read_text(encoding="utf-8"), end="")

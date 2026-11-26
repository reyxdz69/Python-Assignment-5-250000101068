# Assignment 5, Question 9
# Print lines containing a particular whole word

from file_examples import demo_directory, read_path, words_in

target = input("Word to find in the log: ").strip().casefold()
with demo_directory() as folder:
    with read_path(folder).open("r", encoding="utf-8") as log:
        found = False
        for line in log:
            if target in words_in(line.casefold()):
                print(line.rstrip("\n"))
                found = True
    if not found:
        print("No lines contain that word.")

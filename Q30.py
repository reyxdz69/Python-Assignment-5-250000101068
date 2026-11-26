# Assignment 5, Question 30
# Close a file explicitly and check its status

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    log = read_path(folder).open("r", encoding="utf-8")
    try:
        print("Closed after opening:", log.closed)
        print("First line:", log.readline().strip())
    finally:
        log.close()
    print("Closed after close():", log.closed)

# Assignment 5, Question 29
# Read from a user-specified byte offset

from file_examples import demo_directory, read_path

offset = int(input("Start reading at byte offset: "))
with demo_directory() as folder:
    path = read_path(folder)
    if 0 <= offset <= path.stat().st_size:
        with path.open("rb") as log:
            log.seek(offset)
            print(log.read().decode("utf-8", errors="replace"), end="")
    else:
        print("Offset must be between zero and the file size in bytes.")

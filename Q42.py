# Assignment 5, Question 42
# Display file name, extension, size and modification time

from datetime import datetime

from file_examples import demo_directory, read_path

with demo_directory() as folder:
    path = read_path(folder)
    if not path.is_file():
        print("Select an existing file.")
    else:
        details = path.stat()
        modified = datetime.fromtimestamp(details.st_mtime)
        print("Name:", path.name)
        print("Extension:", path.suffix or "(none)")
        print("Size in bytes:", details.st_size)
        print("Last modified:", modified.strftime("%Y-%m-%d %H:%M:%S"))

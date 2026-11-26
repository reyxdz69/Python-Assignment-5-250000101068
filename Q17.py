# Assignment 5, Question 17
# Copy the contents of one text file to another

from file_examples import demo_directory, output_path, read_path

with demo_directory() as folder:
    source = read_path(folder)
    # Copy bytes so line endings and text encoding stay exactly as stored.
    data = source.read_bytes()
    destination = output_path("campus_log_copy.txt")
    destination.write_bytes(data)
    print(f"Copied {source.name} to {destination}")

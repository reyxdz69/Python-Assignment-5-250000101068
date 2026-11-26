# Assignment 5, Question 11
# Create a file and write a welcome message

from file_examples import output_path

path = output_path("python_lab_welcome.txt")
with path.open("w", encoding="utf-8") as notice:
    notice.write("Welcome to the Python lab. Check your seat number before starting.\n")
print("Saved welcome message to", path)

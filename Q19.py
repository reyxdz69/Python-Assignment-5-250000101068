# Assignment 5, Question 19
# Store a multiplication table in a file

from file_examples import output_path

number = int(input("Which multiplication table should be saved? "))
path = output_path(f"table_{number}.txt")
with path.open("w", encoding="utf-8") as table:
    for factor in range(1, 11):
        table.write(f"{number} x {factor} = {number * factor}\n")
print("Saved multiplication table to", path)

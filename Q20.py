# Assignment 5, Question 20
# Save the first 100 natural numbers

from file_examples import output_path

path = output_path("natural_numbers_1_to_100.txt")
with path.open("w", encoding="utf-8") as numbers:
    for number in range(1, 101):
        numbers.write(f"{number}\n")
print("Saved the numbers 1 through 100 to", path)

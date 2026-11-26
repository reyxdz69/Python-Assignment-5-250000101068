# Assignment 5, Question 18
# Store a student name, roll number and marks

from file_examples import output_path

name = input("Student name: ").strip()
roll_number = input("Roll number: ").strip()
marks = float(input("Practical marks out of 100: "))

path = output_path("practical_result.txt")
with path.open("w", encoding="utf-8") as record:
    record.write(f"Name: {name}\nRoll number: {roll_number}\nMarks: {marks:g}/100\n")
print("Saved student details to", path)

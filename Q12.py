# Assignment 5, Question 12
# Write five student names to a file

from file_examples import output_path

names = ["Meera Joshi", "Dev Rawat", "Ira Bisht", "Kabir Negi", "Naina Rana"]
path = output_path("sample_workshop_register.txt")

with path.open("w", encoding="utf-8") as register:
    for name in names:
        register.write(name + "\n")

print(f"Saved {len(names)} sample names to {path}")

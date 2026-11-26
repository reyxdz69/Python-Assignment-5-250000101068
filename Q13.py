# Assignment 5, Question 13
# Write multiple lines using writelines()

from file_examples import output_path

reminders = [
    "09:45 - Pick up a lab key.\n",
    "10:00 - Check the station readings.\n",
    "10:30 - Export the log.\n",
]
path = output_path("station_rounds.txt")
with path.open("w", encoding="utf-8") as schedule:
    schedule.writelines(reminders)
print("Saved rounds schedule to", path)

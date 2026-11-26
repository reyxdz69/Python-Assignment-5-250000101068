# Assignment 5, Question 45
# Create a directory using os

import os
from pathlib import Path

path = Path("assignment_output") / "station_archive"
os.makedirs(path, exist_ok=True)
print("Directory ready:", path)

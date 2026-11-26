'''Sample input files and output paths shared by Assignment 5.'''

import re
import sys
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

STATION_LOG = (
    "Library roof: HeatWatch sensor 31.6 C\n"
    "Workshop entrance: HeatWatch sensor 33.1 C\n"
    "Library desk: charger checked out at 10:30\n"
    "Main gate: shuttle departed at 11:00\n"
)


@contextmanager
def demo_directory():
    with TemporaryDirectory(prefix="python_lab_") as directory:
        folder = Path(directory)
        (folder / "campus_log.txt").write_text(STATION_LOG, encoding="utf-8")
        (folder / "dispatch_log.txt").write_text(
            "Honey Chain: batch HC-118 sealed.\n", encoding="utf-8"
        )
        yield folder


def read_path(folder):
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return folder / "campus_log.txt"


def output_path(filename):
    folder = Path("assignment_output")
    folder.mkdir(exist_ok=True)
    return folder / filename


def words_in(text):
    return re.findall(r"[^\W_]+(?:['’][^\W_]+)*", text)

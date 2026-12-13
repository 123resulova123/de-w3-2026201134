# CSV oxuyan funksiya
import csv

from db import ID


def read(name):
    with open(f"fitnes_{name}_{ID}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))

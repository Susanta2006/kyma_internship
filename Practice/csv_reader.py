import csv
from pathlib import Path

file_path=Path(__file__).resolve().parent.parent/"practice"/"data"/"students.csv"

with open(file_path,"r", newline="") as f:
    reader=csv.DictReader(f)
    for row in reader:
        print(row["Name"], row["Age"], row["Subject"], row["Grade"])

"""CSV: reading and writing comma-separated data.
Use case: importing/exporting simple tabular datasets.
Built into Python; no installation needed.
"""
import csv

rows = [
    ["Name", "Score"],
    ["Asha", 85],
    ["Ravi", 92],
]
with open("scores.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

with open("scores.csv", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)

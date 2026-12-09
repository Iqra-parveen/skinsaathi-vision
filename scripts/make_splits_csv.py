from pathlib import Path
import csv

rows = []
for f in sorted(Path("clean_data").rglob("*")):
    if f.is_file():
        rows.append([f.name, f.parts[1], f.parts[2]])  # file, split, label

with open("skin_type_splits.csv", "w", newline="") as out:
    w = csv.writer(out)
    w.writerow(["file", "split", "label"])
    w.writerows(rows)
print(len(rows), "rows")
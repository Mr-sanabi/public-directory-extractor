import csv

def save_csv(filename, rows):
    if not rows:
        return 
    
    fields = rows[0].keys()

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
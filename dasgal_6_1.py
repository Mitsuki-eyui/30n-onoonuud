import csv

with open("students.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([
        ["нэр", "нас"],
        ["Бат", 18],
        ["Сараа", 19]
    ])

with open("students.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(f"{row['нэр']} {row['нас']} настай")

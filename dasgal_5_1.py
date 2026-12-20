import csv

with open("students.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["нэр", "нас"])
    writer.writerow(["Бат", 18])
    writer.writerow(["Сараа", 19])
    writer.writerow(["Дорж", 17])

with open("students.csv", "r", encoding="utf-8") as f:
    print(f.read().strip())

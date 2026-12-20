import csv

data = [{"нэр": "Бат", "оноо": 85}, {"нэр": "Сараа", "оноо": 92}]
with open("scores.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["нэр", "оноо"])
    writer.writeheader()
    writer.writerows(data)

with open("scores.csv", "r", encoding="utf-8") as f:
    print(f.read().strip())

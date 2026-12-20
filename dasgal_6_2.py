import csv

with open("scores.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([
        ["нэр", "оноо"],
        ["Бат", 85],
        ["Сараа", 92],
        ["Дорж", 78]
    ])

with open("scores.csv", "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
    top = max(rows, key=lambda r: int(r["оноо"]))
    print(f"Тэргүүн: {top['нэр']} {top['оноо']}")

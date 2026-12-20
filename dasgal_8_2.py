import json

data = [
    {"нэр": "Бат", "оноо": 85},
    {"нэр": "Сараа", "оноо": 92},
    {"нэр": "Дорж", "оноо": 78}
]
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)

with open("students.json", "r", encoding="utf-8") as f:
    students = json.load(f)
    count = len(students)
    avg = sum(s["оноо"] for s in students) / count
    print("Оюутны тоо:", count)
    print(f"Дундаж: {avg:.1f}")

import json

students = [{"нэр": "Бат", "оноо": 85}, {"нэр": "Сараа", "оноо": 92}]
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, ensure_ascii=False, indent=2)

with open("students.json", "r", encoding="utf-8") as f:
    print(f.read().strip())

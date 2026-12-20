import csv

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = int(score)

    def __str__(self):
        return f"{self.name}: {self.score} оноо"

with open("scores.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([
        ["нэр", "оноо"],
        ["Бат", 85],
        ["Сараа", 92]
    ])

students = []
with open("scores.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        students.append(Student(row["нэр"], row["оноо"]))

for s in students:
    print(s)

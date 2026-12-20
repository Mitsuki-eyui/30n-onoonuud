import csv


class Oyutan:
    def __init__(self, ner, onoo):
        self.ner = ner
        self.onoo = onoo


oyutnuud = [
    Oyutan("Бат", 78),
    Oyutan("Сараа", 92),
    Oyutan("Тэмүүлэн", 85),
    Oyutan("Номин", 65),
]

with open("dun.csv", "w", encoding="utf-8", newline="") as f:
    bichigch = csv.writer(f)
    bichigch.writerow(["ner", "onoo"])
    for o in oyutnuud:
        bichigch.writerow([o.ner, o.onoo])

print("dun.csv файлд хадгаллаа")

unshsan = []
with open("dun.csv", "r", encoding="utf-8") as f:
    for mor in csv.DictReader(f):
        unshsan.append(Oyutan(mor["ner"], int(mor["onoo"])))

dundaj = sum(o.onoo for o in unshsan) / len(unshsan)
print(f"Нийт {len(unshsan)} оюутан, дундаж: {dundaj}")
print("80 ба түүнээс дээш оноотой:")
for o in unshsan:
    if o.onoo >= 80:
        print(f"{o.ner}: {o.onoo}")
